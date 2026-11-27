using System;
using System.IO;
using System.Reflection;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

/// <summary>Opt-in Play Mode smoke check for the revised art; run in an isolated project copy.</summary>
[InitializeOnLoad]
public static class AngkorArtVerification
{
    const string Running = "AngkorArtVerification.Running";
    const string Phase = "AngkorArtVerification.Phase";
    const BindingFlags Private = BindingFlags.Instance | BindingFlags.NonPublic;
    static readonly string Output = Path.GetFullPath("AngkorVerification");

    static AngkorArtVerification()
    {
        EditorApplication.update += Tick;
    }

    public static void Run()
    {
        AngkorArtIntegration.InstallExistingScenes();
        EditorSceneManager.OpenScene("Assets/Scenes/GameplayLevel1.unity");
        LevelLaunchContext.Set(1, 1);
        SessionState.SetInt(Phase, 0);
        SessionState.SetBool(Running, true);
        Directory.CreateDirectory(Output);
        EditorApplication.EnterPlaymode();
    }

    static void Require(bool condition, string message)
    {
        if (!condition) throw new InvalidOperationException(message);
    }

    static void Tick()
    {
        if (!SessionState.GetBool(Running, false) || !EditorApplication.isPlaying)
            return;
        try
        {
            var phase = SessionState.GetInt(Phase, 0);
            if (phase == 0 && Time.time > 10f)
            {
                VerifyAndExercise();
                SessionState.SetInt(Phase, 1);
                SessionState.SetFloat("AngkorArtVerification.Wait", Time.time + 3f);
            }
            else if (phase == 1 && Time.time > SessionState.GetFloat("AngkorArtVerification.Wait", 0))
            {
                var board = UnityEngine.Object.FindFirstObjectByType<GridBoard>();
                var motor = UnityEngine.Object.FindFirstObjectByType<PlayerGridMotor>();
                var target = new Vector2Int(SessionState.GetInt("AngkorArtVerification.TargetX", -1), SessionState.GetInt("AngkorArtVerification.TargetY", -1));
                Require(motor.GridPosition == target, "Illustrated player did not complete the tested grid step.");
                Require(board.ExitUnlocked, "Exit did not unlock after three red pickups.");
                var door = (SpriteRenderer)typeof(GridBoard).GetField("doorView", Private).GetValue(board);
                Require(door.sprite.name == "exit_door_open", "Open gateway sprite was not applied.");
                Capture(board.DoorWorldPosition, 4f, "unity_exit_open.png");
                File.WriteAllText(Path.Combine(Output, "verification.txt"),
                    "PASS: Unity compilation, existing scene references, 128 PPU/feet pivot, illustrated player movement, left mirroring, dirt clearing, red pickup/three-red exit unlock, aligned gateway states.\n" +
                    "Screenshots captured from the running world camera; HUD/touch/device performance not tested.\n");
                Debug.Log("ANGKOR_RUNTIME_VERIFICATION_PASS");
                SessionState.SetBool(Running, false);
                EditorApplication.Exit(0);
            }
        }
        catch (Exception error)
        {
            SessionState.SetBool(Running, false);
            File.WriteAllText(Path.Combine(Output, "failure.txt"), error.ToString());
            Debug.LogException(error);
            EditorApplication.Exit(1);
        }
    }

    static void VerifyAndExercise()
    {
        var board = UnityEngine.Object.FindFirstObjectByType<GridBoard>();
        var motor = UnityEngine.Object.FindFirstObjectByType<PlayerGridMotor>();
        var session = GameplaySessionController.Instance;
        Require(board != null && motor != null && session != null, "Gameplay objects missing.");
        var boardSO = new SerializedObject(board);
        Require(boardSO.FindProperty("floorSprite").objectReferenceValue.name == "floor_stone", "Floor missing.");
        var idle = (Sprite)new SerializedObject(motor).FindProperty("walkSide").GetArrayElementAtIndex(1).objectReferenceValue;
        Require(idle != null && Mathf.Abs(idle.pixelsPerUnit - 128f) < .001f, "Directional player not imported at 128 PPU.");
        Require(Mathf.Abs(idle.pivot.y / idle.rect.height - .04f) < .001f, "Explorer feet pivot incorrect.");
        var renderer = (SpriteRenderer)typeof(PlayerGridMotor).GetField("spriteRenderer", Private).GetValue(motor);
        var face = typeof(PlayerGridMotor).GetMethod("Face", Private);
        face.Invoke(motor, new object[] { Vector2Int.left });
        Require(renderer.sprite == idle && renderer.flipX, "Left-facing courtyard explorer is incorrect.");
        face.Invoke(motor, new object[] { Vector2Int.right });
        Require(renderer.sprite == idle && !renderer.flipX, "Right-facing courtyard explorer is incorrect.");
        Capture(board.CellToWorld(board.Spawn.x + 2, board.Spawn.y + 2), 4.5f, "unity_spawn.png");
        Capture(board.WorldCenter, board.Height * .60f + 1f, "unity_level_overview.png");
        Capture(board.DoorWorldPosition, 4f, "unity_exit_closed.png");
        // Exercise a real motor step into an adjacent open cell.
        Require(session.AcceptsInput, "Session did not accept input after tutorial pan.");
        var start = motor.GridPosition;
        foreach (var delta in new[] { Vector2Int.right, Vector2Int.up, Vector2Int.left, Vector2Int.down })
        {
            var target = start + delta;
            if (board.IsBlocked(target.x, target.y)) continue;
            var routine = (System.Collections.IEnumerator)typeof(PlayerGridMotor).GetMethod("TryStepRoutine", Private).Invoke(motor, new object[] { delta, session });
            motor.StartCoroutine(routine);
            SessionState.SetInt("AngkorArtVerification.TargetX", target.x);
            SessionState.SetInt("AngkorArtVerification.TargetY", target.y);
            break;
        }
        // Exercise existing dig and pickup APIs using the revised SpriteRenderers.
        var reds = 0;var dug = false;
        for (var y = 0; y < board.Height; y++)
            for (var x = 0; x < board.Width; x++)
            {
                if (!dug && board.GetCell(x, y) == GridCell.Dirt)
                {
                    Require(board.TryDig(x, y) && board.GetCell(x, y) == GridCell.Floor, "Dig did not clear the dirt cell.");
                    dug = true;
                }
                if (reds < 3 && board.GetCell(x, y) == GridCell.RedGem)
                {
                    session.OnGemCell(new Vector2Int(x, y));
                    reds++;
                }
            }
        Require(dug && reds == 3, "Insufficient objectives for the smoke check.");
    }

    static void Capture(Vector3 center, float halfHeight, string filename)
    {
        var go = new GameObject("VerificationCamera");
        var camera = go.AddComponent<Camera>();
        camera.CopyFrom(Camera.main);
        camera.enabled = false;
        camera.transform.position = new Vector3(center.x, center.y, -10f);
        camera.orthographicSize = halfHeight;
        camera.rect = new Rect(0, 0, 1, 1);
        var target = new RenderTexture(1920, 1080, 24);
        camera.targetTexture = target;
        camera.Render();
        var previous = RenderTexture.active;
        RenderTexture.active = target;
        var image = new Texture2D(1920, 1080, TextureFormat.RGBA32, false);
        image.ReadPixels(new Rect(0, 0, 1920, 1080), 0, 0);
        image.Apply();
        File.WriteAllBytes(Path.Combine(Output, filename), image.EncodeToPNG());
        RenderTexture.active = previous;
        camera.targetTexture = null;
        UnityEngine.Object.DestroyImmediate(image);
        UnityEngine.Object.DestroyImmediate(target);
        UnityEngine.Object.DestroyImmediate(go);
    }
}

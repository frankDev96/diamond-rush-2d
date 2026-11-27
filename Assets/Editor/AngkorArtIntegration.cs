using System;
using System.Collections.Generic;
using System.IO;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

/// <summary>Updates art references in existing scenes without recreating their UI or layouts.</summary>
public static class AngkorArtIntegration
{
    static readonly Dictionary<string, string> BoardSprites = new Dictionary<string, string>
    {
        { "floorSprite", "floor_stone.png" }, { "floorAltSprite", "floor_stone_alt.png" },
        { "floorMossSprite", "floor_moss.png" }, { "floorCrackedSprite", "floor_cracked.png" },
        { "dirtSprite", "dirt_soft.png" }, { "wallSprite", "wall_block.png" },
        { "wallTopSprite", "wall_top.png" }, { "jungleFillSprite", "jungle_fill.png" },
        { "jungleEdgeSprite", "bush_edge.png" }, { "gemSprite", "red_diamond.png" },
        { "checkpointSprite", "checkpoint_pad.png" },
        { "doorClosedSprite", "exit_door_closed.png" }, { "doorOpenSprite", "exit_door_open.png" }
    };

    [MenuItem("Diamond Rush/Install Revised Angkor Art")]
    public static void Install()
    {
        if (!EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo())
            return;
        InstallExistingScenes();
    }

    public static void InstallExistingScenes()
    {
        GameplayArtImporter.InstallBlenderExports();
        var previous = EditorSceneManager.GetSceneManagerSetup();
        try
        {
            foreach (var path in Directory.GetFiles("Assets/Scenes", "GameplayLevel*.unity"))
            {
                var scene = EditorSceneManager.OpenScene(path, OpenSceneMode.Single);
                foreach (var root in scene.GetRootGameObjects())
                {
                    foreach (var board in root.GetComponentsInChildren<GridBoard>(true))
                    {
                        var so = new SerializedObject(board);
                        foreach (var pair in BoardSprites)
                            so.FindProperty(pair.Key).objectReferenceValue = RequiredSprite(pair.Value);
                        so.FindProperty("doorWidthCells").floatValue = 2.7f;
                        so.FindProperty("doorSlotHeightNormalized").floatValue = 0.4f;
                        so.ApplyModifiedPropertiesWithoutUndo();
                    }
                    foreach (var motor in root.GetComponentsInChildren<PlayerGridMotor>(true))
                    {
                        if (scene.name == "GameplayLevel1")
                        {
                            GameplayLevel1Builder.BindCourtyardExplorer(motor);
                            continue;
                        }
                        var so = new SerializedObject(motor);
                        var idle = RequiredSprite("explorer_illustrated_idle.png");
                        so.FindProperty("illustratedIdleSprite").objectReferenceValue = idle;
                        var renderer = so.FindProperty("spriteRenderer").objectReferenceValue as SpriteRenderer;
                        if (renderer != null)
                            renderer.sprite = idle;
                        so.ApplyModifiedPropertiesWithoutUndo();
                    }
                }
                EditorSceneManager.MarkSceneDirty(scene);
                if (!EditorSceneManager.SaveScene(scene))
                    throw new IOException("Could not save revised art in " + path);
                Debug.Log("ANGKOR_ART_INSTALLED " + path);
            }
            AssetDatabase.SaveAssets();
        }
        finally
        {
            if (Array.Exists(previous, setup => setup.isLoaded && setup.isActive))
                EditorSceneManager.RestoreSceneManagerSetup(previous);
        }
    }

    static Sprite RequiredSprite(string filename)
    {
        var sprite = GameplayArtImporter.Load(filename);
        if (sprite == null)
            throw new InvalidOperationException("Missing Angkor sprite: " + filename);
        return sprite;
    }
}

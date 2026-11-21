using System;
using System.Linq;
using UnityEditor;
using UnityEditor.Build.Reporting;
using UnityEngine;

public static class AiHarnessBuild
{
    static string Value(string key, string fallback = null)
    {
        var args = Environment.GetCommandLineArgs();
        var index = Array.IndexOf(args, key);
        return index >= 0 && index + 1 < args.Length ? args[index + 1] : fallback;
    }

    public static void PerformBuild()
    {
        try
        {
            var scene = Value("-aiHarnessScene");
            var output = Value("-aiHarnessOutput");
            var targetText = Value("-aiHarnessTarget", "WebGL");
            var width = int.Parse(Value("-aiHarnessWidth", "1024"));
            var height = int.Parse(Value("-aiHarnessHeight", "571"));
            if (string.IsNullOrWhiteSpace(scene) || string.IsNullOrWhiteSpace(output))
                throw new InvalidOperationException("Scene and output arguments are required.");
            var projectRoot = System.IO.Directory.GetParent(Application.dataPath).FullName;
            if (System.IO.Path.IsPathRooted(scene))
            {
                var normalizedRoot = projectRoot.TrimEnd(System.IO.Path.DirectorySeparatorChar, System.IO.Path.AltDirectorySeparatorChar) + System.IO.Path.DirectorySeparatorChar;
                if (!scene.StartsWith(normalizedRoot, StringComparison.OrdinalIgnoreCase))
                    throw new InvalidOperationException("Harness scene must be inside the isolated project copy.");
                scene = scene.Substring(normalizedRoot.Length);
            }
            scene = scene.Replace('\\', '/');
            if (!System.IO.File.Exists(System.IO.Path.Combine(projectRoot, scene)))
                throw new System.IO.FileNotFoundException("Harness scene is missing.", scene);

            var target = (BuildTarget)Enum.Parse(typeof(BuildTarget), targetText, true);
            var group = BuildPipeline.GetBuildTargetGroup(target);
            if (!EditorUserBuildSettings.SwitchActiveBuildTarget(group, target))
                throw new InvalidOperationException("Could not switch the isolated project to " + target + ".");

            EditorBuildSettings.scenes = new[] { new EditorBuildSettingsScene(scene, true) };
            PlayerSettings.defaultWebScreenWidth = width;
            PlayerSettings.defaultWebScreenHeight = height;
            PlayerSettings.WebGL.compressionFormat = WebGLCompressionFormat.Disabled;
            PlayerSettings.WebGL.decompressionFallback = false;
            EditorUserBuildSettings.buildAppBundle = false;

            var options = new BuildPlayerOptions
            {
                scenes = EditorBuildSettings.scenes.Where(item => item.enabled).Select(item => item.path).ToArray(),
                locationPathName = output,
                target = target,
                options = BuildOptions.Development,
            };
            var report = BuildPipeline.BuildPlayer(options);
            Debug.Log("AI_HARNESS_BUILD_RESULT=" + report.summary.result +
                      " errors=" + report.summary.totalErrors +
                      " warnings=" + report.summary.totalWarnings +
                      " output=" + output);
            EditorApplication.Exit(report.summary.result == BuildResult.Succeeded ? 0 : 1);
        }
        catch (Exception error)
        {
            Debug.LogException(error);
            EditorApplication.Exit(1);
        }
    }
}

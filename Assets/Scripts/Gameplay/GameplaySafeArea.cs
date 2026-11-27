using UnityEngine;

/// <summary>Fit the screen-space control group to the current device safe area.</summary>
[RequireComponent(typeof(RectTransform))]
public sealed class GameplaySafeArea : MonoBehaviour
{
    RectTransform panel;

    void Awake() => panel = (RectTransform)transform;

    void LateUpdate()
    {
        if (Screen.width <= 0 || Screen.height <= 0) return;
        var size = new Vector2(Screen.width, Screen.height);
        var area = Screen.safeArea;
        var min = area.min / size;
        var max = area.max / size;
        if (panel.anchorMin != min || panel.anchorMax != max)
        {
            panel.anchorMin = min;
            panel.anchorMax = max;
            panel.offsetMin = panel.offsetMax = Vector2.zero;
        }
    }
}

# Revised Angkor art — Unity integration

The user's instruction to implement the newly generated assets authorizes this integration. R02 modular art is installed in the existing Level 1 and Level 2 scenes. The original playable layouts, UI and scene hierarchy remain in place; the provisional 40×26 Blender map has not replaced them.

## See it in the game

Open `Assets/Scenes/GameplayLevel1.unity` in Unity and press Play. If it was already open during the file update, reopen it so Unity loads the saved art references. Level 2 uses the same installed kit.

The running-world captures are [entrance/player](../BlenderStudio/renders/AngkorRuntime/UnityVerification/unity_spawn.png), [level overview](../BlenderStudio/renders/AngkorRuntime/UnityVerification/unity_level_overview.png), [closed gateway](../BlenderStudio/renders/AngkorRuntime/UnityVerification/unity_exit_closed.png), and [open gateway](../BlenderStudio/renders/AngkorRuntime/UnityVerification/unity_exit_open.png). They were captured from a camera in Play Mode; they exclude the screen-space HUD.

## Installed art and behavior

Fifteen exported PNGs cover four floor variants, two carved wall caps, brown dirt, red gem, checkpoint pad, decorative torch, foliage edge, periodic jungle fill, illustrated explorer idle, and aligned closed/open gateways. The decorative torch is available as an asset; no new trap or torch-placement mechanic was added. Checkpoint art appears wherever the existing layout uses a checkpoint.

World tiles/props use 128×128, foliage 256×256, explorer 160×256, and gateways 384×384. All import at 128 pixels/unit with Full Rect mesh, bilinear filtering, no mipmaps, uncompressed RGBA and alpha transparency. Explorer pivot is `(0.5, 0.04)`; other pivots are centered. Only jungle fill repeats.

The explorer uses the new illustrated idle with existing procedural movement/bob and horizontal mirroring. Directional illustrated walk sheets are still needed; the old walk assets remain on disk and the new override can be cleared to use them. This is not a new animated character sheet.

Brown dirt occupies a stable cell footprint rather than swaying like foliage. Border bushes render behind the gateway, and the jungle fill uses its full periodic image rather than cropping a partial tile. Gateway width is 2.7 cells; three progression sockets sit at 40% of its frame height. Interactive pickups, door swapping and grid rules remain runtime objects.

## Source and maintenance

- Editable source: [Angkor_Crop_Architecture_R02.blend](../BlenderStudio/Angkor_Crop_Architecture_R02.blend).
- Reproducible render: [export_angkor_runtime.py](../BlenderStudio/scripts/export_angkor_runtime.py). Run it in Blender with the R02 source loaded; exports go to `BlenderStudio/renders/AngkorRuntime/`, without changing the Blender source.
- Canonical install PNGs: `ArtSource/Gameplay/AngkorBlenderR02/`. Copy accepted rerenders here before installing.
- Runtime output: `Assets/Art/Gameplay/Angkor/`. Existing filenames/GUIDs remain stable; explorer idle has a new filename.
- Unity menu: **Diamond Rush → Install Revised Angkor Art**. This uses [AngkorArtIntegration.cs](../Assets/Editor/AngkorArtIntegration.cs) to update sprite references in existing gameplay scenes through Unity's serialization API. It asks to save any currently unsaved scene before switching scenes.
- **Process Gameplay Art** reapplies the canonical Blender PNGs after legacy source processing, so processing the old source folder does not leave the shipping art reverted.
- The existing scene builder also wires the new idle and gateway framing into future builds. No automatic layout-version rebuild was needed: the integration edits existing scenes directly.

The [export manifest](../BlenderStudio/renders/AngkorRuntime/runtime_export_manifest.json) records collections, frame sizes, projection and pivots. Painted texture/cutout prompts remain in the [provenance document](../BlenderStudio/textures/AngkorVisualPrototype/PROMPTS.md); no new image generation was needed for integration.

## Verification and preservation

Unity 6000.6.6f1 compiled the integration and passed an opt-in Play Mode smoke check in a separate project copy. [Verification result](../BlenderStudio/renders/AngkorRuntime/UnityVerification/verification.txt) and [Unity log](../BlenderStudio/renders/AngkorRuntime/UnityVerification/unity-verification.log) are retained.

Checks exercised the illustrated player completing an actual grid step, horizontal mirroring, feet pivot/PPU, dirt clearing, three red pickups, exit unlocking and the open-gateway sprite. Screenshots exposed and then confirmed corrections to gateway occlusion and jungle repetition. The harness is [AngkorArtVerification.cs](../Assets/Editor/AngkorArtVerification.cs); run its `Run` entry point in an isolated Unity copy. Automatic scene builders were disabled only in that temporary copy to prevent unrelated rebuilds during verification.

Both installed scenes preserve all 499 original serialized object IDs. Scene changes are limited to the illustrated idle reference/initial sprite and gateway framing. Existing art GUIDs were checked before copying the Unity-saved scenes back. Original scene/art files and metadata are backed up under `BlenderStudio/backups/BeforeUnityArtIntegration/Assets/`, with a hash manifest. Existing font edits were preserved.

Level 1 received the runtime smoke check; Level 2 received art-reference installation. Android/touch, HUD coverage, directional animation, later stages and device performance remain unverified by this task.

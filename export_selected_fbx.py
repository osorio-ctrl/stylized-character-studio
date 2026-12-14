# SPDX-License-Identifier: MIT
"""Run in Unreal Editor with selected Animation Sequence assets."""
from pathlib import Path
import unreal

DEST = Path.home() / "Downloads" / "ChibiMotionLocal"

def export_selected():
    selected = unreal.EditorUtilityLibrary.get_selected_assets()
    clips = [item for item in selected if isinstance(item, unreal.AnimSequence)]
    if not clips:
        raise RuntimeError("Select Animation Sequence assets before running this script.")
    DEST.mkdir(parents=True, exist_ok=True)
    failures = []
    for clip in clips:
        name = clip.get_name()
        output = DEST / (name + ".fbx")
        if output.exists():
            unreal.log_warning(f"Not overwriting: {output}")
            continue
        options = unreal.FbxExportOption()
        options.set_editor_property("export_preview_mesh", False)
        task = unreal.AssetExportTask()
        task.set_editor_property("object", clip)
        task.set_editor_property("exporter", unreal.AnimSequenceExporterFBX())
        task.set_editor_property("options", options)
        task.set_editor_property("filename", str(output))
        task.set_editor_property("automated", True)
        task.set_editor_property("prompt", False)
        task.set_editor_property("replace_identical", False)
        if not unreal.Exporter.run_asset_export_task(task) or not output.is_file() or not output.stat().st_size:
            failures.append(name)
        else:
            unreal.log(f"Exported {output}")
    if failures:
        raise RuntimeError("FBX export failed: " + ", ".join(failures))
    unreal.log(f"Local folder: {DEST}")

if __name__ == "__main__":
    export_selected()

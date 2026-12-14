# SPDX-License-Identifier: MIT
"""Export all project AnimSequence assets locally. Run inside Unreal Editor.

Use CHIBI_EXPORT_ROOT to override the local output directory.
Re-run to resume. The JSON report is local and contains per-asset results.
"""
import json
import os
import shutil
from pathlib import Path

import unreal

DEST = Path(os.environ.get("CHIBI_EXPORT_ROOT", str(
    Path.home() / "Downloads" / "ChibiMotionLocal" / "library")))
MIN_FREE_BYTES = 5 * 1024**3


def valid_fbx(path):
    if not path.is_file() or path.stat().st_size < 256:
        return False
    with path.open("rb") as stream:
        return stream.read(18).startswith((b"Kaydara FBX Binary", b"; FBX"))


def export_clip(package, output):
    asset = unreal.load_asset(package)
    if not isinstance(asset, unreal.AnimSequence):
        raise RuntimeError("Could not load animation sequence")
    output.parent.mkdir(parents=True, exist_ok=True)
    staging = output.with_name(output.stem + ".partial.fbx")
    if staging.exists():
        staging.unlink()
    options = unreal.FbxExportOption()
    options.set_editor_property("export_preview_mesh", False)
    task = unreal.AssetExportTask()
    for name, value in {
        "object": asset,
        "exporter": unreal.AnimSequenceExporterFBX(),
        "options": options,
        "filename": str(staging),
        "automated": True,
        "prompt": False,
        "replace_identical": False,
    }.items():
        task.set_editor_property(name, value)
    if not unreal.Exporter.run_asset_export_task(task) or not valid_fbx(staging):
        raise RuntimeError("FBX exporter failed or output is incomplete")
    if output.exists():
        raise RuntimeError("Existing target requires review")
    staging.rename(output)


def write_report(report):
    pending = DEST / "export-report.tmp"
    pending.write_text(json.dumps(report, indent=2), encoding="utf-8")
    pending.replace(DEST / "export-report.json")


def main():
    DEST.mkdir(parents=True, exist_ok=True)
    registry = unreal.AssetRegistryHelpers.get_asset_registry()
    registry.search_all_assets(True)
    assets = registry.get_assets_by_class(
        unreal.TopLevelAssetPath("/Script/Engine", "AnimSequence"), True)
    packages = sorted({str(asset.package_name) for asset in assets
                       if str(asset.package_name).startswith("/Game/")})
    report = {"total": len(packages), "exported": 0, "existing": 0,
              "failed": 0, "complete": False, "clips": []}
    write_report(report)
    unreal.log("CHIBI_BATCH total=" + str(report["total"]))
    for index, package in enumerate(packages):
        if shutil.disk_usage(DEST).free < MIN_FREE_BYTES:
            unreal.log_warning("CHIBI_BATCH stopped: less than 5 GiB free")
            break
        relative = Path(package.removeprefix("/Game/") + ".fbx")
        output = DEST / relative
        record = {"asset": package, "file": relative.as_posix()}
        try:
            if valid_fbx(output):
                state = "existing"
            elif output.exists():
                raise RuntimeError("Existing target is not a valid FBX")
            else:
                export_clip(package, output)
                state = "exported"
            record["status"] = state
        except Exception as error:
            state = "failed"
            record.update(status=state, error=str(error))
        report[state] += 1
        report["clips"].append(record)
        if (index + 1) % 10 == 0:
            write_report(report)
            unreal.log("CHIBI_BATCH processed=%d/%d failed=%d" %
                       (index + 1, report["total"], report["failed"]))
        if (index + 1) % 50 == 0:
            unreal.SystemLibrary.collect_garbage()
    report["complete"] = len(report["clips"]) == report["total"]
    write_report(report)
    unreal.log("CHIBI_BATCH finished total=%d exported=%d existing=%d failed=%d complete=%s" %
               (report["total"], report["exported"], report["existing"],
                report["failed"], report["complete"]))
    if not report["complete"] or report["failed"]:
        raise RuntimeError("Batch needs review; see local export-report.json")


if __name__ == "__main__":
    main()
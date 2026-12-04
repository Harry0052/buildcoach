"""Build an interactive, read-only gallery from actual OpenCV evidence reports."""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
from pathlib import Path

from buildcoach.contracts import load_kit
from buildcoach.evaluate import evaluate_step, observe_image
from buildcoach.markers import DICTIONARY_NAME, scan_markers
from buildcoach.normalize import decode_image

ROOT = Path(__file__).resolve().parents[1]
PHOTOS = ROOT / "examples" / "photographs"


def _round1(value: float) -> float:
    """One decimal, matching the side lengths stored on evidence reports."""
    return round(float(value), 1)


def _published_floor(floor: float) -> int | float:
    whole = int(floor)
    if float(whole) == float(floor):
        return whole
    return floor


def make_gallery() -> dict:
    manifest = json.loads((PHOTOS / "manifest.json").read_text(encoding="utf-8"))
    kit = load_kit()
    floor = float(kit["limits"]["min_marker_side_px"])
    stops = []
    calibration = None
    for photo in manifest["inputs"]:
        data = (PHOTOS / photo["filename"]).read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        gray = decode_image(data, kit["limits"])
        scan = scan_markers(gray)
        photo["sha256"] = digest
        photo["width_px"] = int(gray.shape[1])
        photo["height_px"] = int(gray.shape[0])
        photo["decoded_markers"] = len(scan.markers)
        photo["rejected_candidates"] = scan.rejected_candidates
        if photo["id"] == "calibration":
            sides = [marker.side_px for marker in scan.markers]
            calibration = {
                "photo": photo,
                "width_px": int(gray.shape[1]),
                "height_px": int(gray.shape[0]),
                "markers": [
                    {
                        "id": marker.marker_id,
                        "corners_px": marker.corners.round(1).tolist(),
                        "side_px": _round1(marker.side_px),
                    }
                    for marker in scan.markers
                ],
                "min_side_px": _round1(min(sides)) if sides else None,
                "max_side_px": _round1(max(sides)) if sides else None,
                "below_floor": sum(1 for side in sides if side < floor),
                "at_or_above_floor": sum(1 for side in sides if side >= floor),
            }
        else:
            stops.append(observe_image(photo["id"], gray, None, digest, kit["limits"]))
    if calibration is None or not calibration["markers"]:
        raise ValueError("Calibration photo did not produce detector evidence")
    reports = {}
    completed_reports = 0
    step_reports = 0
    for step in kit["steps"]:
        step_id = step["id"]
        pair = {
            "one": evaluate_step(kit, step_id, stops[:1]),
            "both": evaluate_step(kit, step_id, stops),
        }
        reports[step_id] = pair
        for report in pair.values():
            step_reports += 1
            completed_reports += int(bool(report["completed"]))
        if completed_reports:
            raise ValueError("An out-of-scope photo should never pass a kit step")
    stand_photos = [photo for photo in manifest["inputs"] if photo["id"] != "calibration"]
    headline = {
        "dictionary": DICTIONARY_NAME,
        "min_marker_side_px": _published_floor(floor),
        "stands": {
            "photograph_count": len(stand_photos),
            "decoded_markers": sum(photo["decoded_markers"] for photo in stand_photos),
            "rejected_candidates": sum(photo["rejected_candidates"] for photo in stand_photos),
            "step_reports": step_reports,
            "completed_reports": completed_reports,
        },
        "calibration": {
            "decoded_markers": calibration["photo"]["decoded_markers"],
            "rejected_candidates": calibration["photo"]["rejected_candidates"],
            "below_floor": calibration["below_floor"],
            "at_or_above_floor": calibration["at_or_above_floor"],
            "min_side_px": calibration["min_side_px"],
            "max_side_px": calibration["max_side_px"],
            "width_px": calibration["width_px"],
            "height_px": calibration["height_px"],
        },
    }
    return {
        "schema_version": "2",
        "headline": headline,
        "sources": {photo["id"]: photo for photo in manifest["inputs"]},
        "calibration": calibration,
        "reports": reports,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "out" / "site")
    args = parser.parse_args()
    data = make_gallery()
    args.out.mkdir(exist_ok=True, parents=True)
    shutil.copytree(ROOT / "demo", args.out, dirs_exist_ok=True)
    for photo in data["sources"].values():
        shutil.copyfile(PHOTOS / photo["filename"], args.out / photo["filename"])
    shutil.copyfile(PHOTOS / "CALIBRATION-LICENSE", args.out / "CALIBRATION-LICENSE")
    (args.out / "evidence.json").write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    (args.out / ".nojekyll").touch()


if __name__ == "__main__":
    main()

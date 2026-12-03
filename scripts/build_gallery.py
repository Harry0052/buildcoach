"""Build an interactive, read-only gallery from actual OpenCV evidence reports."""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
from pathlib import Path

from buildcoach.contracts import load_kit
from buildcoach.evaluate import evaluate_step, observe_image
from buildcoach.markers import detect_markers
from buildcoach.normalize import decode_image

ROOT = Path(__file__).resolve().parents[1]
PHOTOS = ROOT / "examples" / "photographs"


def make_gallery() -> dict:
    manifest = json.loads((PHOTOS / "manifest.json").read_text(encoding="utf-8"))
    kit = load_kit()
    stops = []
    calibration = None
    for photo in manifest["inputs"]:
        data = (PHOTOS / photo["filename"]).read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        gray = decode_image(data, kit["limits"])
        photo["sha256"] = digest
        if photo["id"] == "calibration":
            # This is a photograph of a printed board rather than an assembly.
            # Detect the actual tags without asserting kit identity or completion.
            markers = detect_markers(gray)
            calibration = {
                "photo": photo,
                "width_px": int(gray.shape[1]),
                "height_px": int(gray.shape[0]),
                "markers": [
                    {"id": marker.marker_id, "corners_px": marker.corners.round(1).tolist()} for marker in markers
                ],
            }
        else:
            stops.append(observe_image(photo["id"], gray, None, digest, kit["limits"]))
    if calibration is None or not calibration["markers"]:
        raise ValueError("Calibration photo did not produce detector evidence")
    reports = {}
    for step in kit["steps"]:
        step_id = step["id"]
        reports[step_id] = {
            "one": evaluate_step(kit, step_id, stops[:1]),
            "both": evaluate_step(kit, step_id, stops),
        }
        if any(report["completed"] for report in reports[step_id].values()):
            raise ValueError("An out-of-scope photo should never pass a kit step")
    return {
        "schema_version": "1",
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

"""Evidence pipeline tests for the public, real-photo gallery."""

import hashlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from build_gallery import PHOTOS, make_gallery  # noqa: E402


def test_real_stand_is_never_accepted_as_desk_ledge():
    gallery = make_gallery()
    for step, view in {"place-base": "top", "seat-upright": "left", "set-lip": "front"}.items():
        reports = gallery["reports"][step]
        for mode, n_images in [("one", 1), ("both", 2)]:
            report = reports[mode]
            assert len(report["inputs"]) == n_images
            assert not report["completed"]
            assert any(finding.get("request", {}).get("view") == view for finding in report["findings"])
            assert not any(picture["detected_ids"] for picture in report["inputs"])


def test_calibration_photo_has_traceable_detected_markers():
    gallery = make_gallery()
    capture = gallery["calibration"]
    assert capture["photo"]["id"] == "calibration"
    assert {0, 1, 2} <= {marker["id"] for marker in capture["markers"]}
    assert "completed" not in capture
    for photo in gallery["sources"].values():
        assert photo["sha256"] == hashlib.sha256((PHOTOS / photo["filename"]).read_bytes()).hexdigest()

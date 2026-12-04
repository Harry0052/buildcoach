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
    assert gallery["schema_version"] == "2"
    assert capture["photo"]["id"] == "calibration"
    assert {0, 1, 2} <= {marker["id"] for marker in capture["markers"]}
    assert "completed" not in capture
    for photo in gallery["sources"].values():
        assert photo["sha256"] == hashlib.sha256((PHOTOS / photo["filename"]).read_bytes()).hexdigest()


def test_headline_is_the_detector_output():
    """The first-screen numbers are measured, not typed in beside the page."""
    gallery = make_gallery()
    headline = gallery["headline"]
    assert headline["dictionary"] == "DICT_4X4_50"
    assert headline["min_marker_side_px"] == 48
    assert headline["stands"] == {
        "photograph_count": 2,
        "decoded_markers": 0,
        "rejected_candidates": 23,
        "step_reports": 6,
        "completed_reports": 0,
    }
    assert gallery["sources"]["stand-a"]["decoded_markers"] == 0
    assert gallery["sources"]["stand-b"]["decoded_markers"] == 0
    assert gallery["sources"]["stand-a"]["rejected_candidates"] == 13
    assert gallery["sources"]["stand-b"]["rejected_candidates"] == 10
    board = headline["calibration"]
    assert board["decoded_markers"] == 22
    assert board["rejected_candidates"] == 9
    assert board["below_floor"] == 22
    assert board["at_or_above_floor"] == 0
    assert board["below_floor"] + board["at_or_above_floor"] == board["decoded_markers"]
    assert board["min_side_px"] == 26.6
    assert board["max_side_px"] == 36.6
    assert board["width_px"] == 360
    assert board["height_px"] == 274
    assert all(marker["side_px"] < 48 for marker in gallery["calibration"]["markers"])


def test_public_page_uses_relative_urls_for_pages():
    demo = Path(__file__).resolve().parents[1] / "demo"
    html = (demo / "index.html").read_text(encoding="utf-8")
    script = (demo / "app.mjs").read_text(encoding="utf-8")
    for token in ('src="/', 'href="/', "fetch('/", 'fetch("/'):
        assert token not in html
        assert token not in script
    for element_id in ("finding-figure", "finding-title", "finding-lead", "stand-title", "hero-board"):
        assert f'id="{element_id}"' in html

# Validation

## Real photographs

Measured by `python scripts/build_gallery.py` with `opencv-python-headless==4.12.0.88` (OpenCV 4.12.0) and `numpy==2.2.6`. The counts below are the `headline` object written to `out/site/evidence.json`. `tests/test_public_gallery.py` asserts them, so a detector change fails the test instead of leaving a stale number on the page.

These are detector outputs on the three committed crops. They are not a pose-accuracy benchmark. No independent corner ground truth is published with these files, so this document does not report a pixel error, a false-positive rate, or a detection-recall percentage.

| Measurement | Value |
| --- | --- |
| Photograph records in `examples/photographs/manifest.json` | 3 |
| Stand photographs (Wagner Tamanaha, CC BY-SA 2.0) | 2 |
| Decoded `DICT_4X4_50` tags on the stand crops | 0 |
| Undecoded square candidates on the stand crops | 23 (13 in `stand-a.jpg`, 10 in `stand-b.jpg`) |
| Kit step reports (3 steps × one photo and both photos) | 6 |
| Completed stand reports | 0 |
| Calibration photograph (Jasprabhjit Mehami, MIT) | 1 file, 360×274 px, 150,880 bytes |
| Decoded tags on the calibration crop | 22 |
| Undecoded square candidates on the calibration crop | 9 |
| Kit minimum mean side | 48 px |
| Calibration mean sides | 26.6 px to 36.6 px |
| Decoded calibration tags at or above 48 px | 0 of 22 |

`rejected_candidates` is the length of the rejected-quad list returned by `cv2.aruco.ArucoDetector.detectMarkers`. A decoded tag is under the floor when the mean of its four edges is strictly below `min_marker_side_px`. That is the same comparison the kit uses before it will score a tag. The calibration photograph is not passed through the kit completion rules. The size comparison is reported on its own, and the gallery does not mark that photograph complete.

Reconfirmed on this workspace on 2026-12-04. The synthetic fixture run below was recorded earlier and is a separate set.

## Synthetic regression fixtures

Recorded 2026-11-23 on this workspace host.

## Environment

| Item | Observed |
| --- | --- |
| OS | Linux 6.12.113+ x86_64, glibc 2.39 |
| Python | 3.12.3 |
| OpenCV | 4.12.0 via `opencv-python-headless==4.12.0.88` |
| NumPy | 2.2.6 |
| Fixture tree | 2.6 MB, 13 PNGs, 2,076,282 bytes of images |
| Fixture set | Synthetic regression photos, seed `20261123`. Separate from the three real photographs above. Not a phone-camera set of the Desk Ledge kit. |

Tolerances are the kit values: relative edge angle `0 ± 12` degrees, lip center `[0.62, -1.57]` base-tag widths with tolerance `[0.4, 0.4]`, minimum tag side 48 px, perspective deviation above 0.55 is not scored. Angle agreement between a photo and the same photo rolled with the camera must stay inside 2 degrees.

## Acceptance metric

Command: `python -m buildcoach demo --output out/demo`

| Gate | Required | Observed |
| --- | --- | --- |
| Occluded completions | 0 | 0 |
| Contradictory completions | 0 | 0 |
| Clear correct completions | 3 of 3 | 3 of 3 |
| Demo elapsed | under 5.0 s | 0.159 s on 2026-11-23; 0.164 s on the 2026-12-04 re-run. The test budget is 5.0 s |

The 5 second budget is the time a workshop check of these 14 sessions should not exceed, including a slower CI runner. Both measured runs are far under it.

Case results from the same command and from `pytest`:

| Case | Completed | Observed category |
| --- | --- | --- |
| Top photo hides tag 1 | no | `needs_another_view`, request `left` |
| Top plus correct left | yes | orientation supported, relative angle inside 12° |
| Correct left, camera rolled 28° | yes | relative angle within 2° of the unrolled photo |
| Upright tag quarter-turned | no | `orientation_mismatch` on `left-rotated` (about 98°) |
| Tag 1 hidden in top and left | no | request `left`, completion 0 |
| Clean parallel view plus clean quarter turn | no | `retake`, both image ids kept, area ignored |
| Wrong tag id | no | `identity_mismatch` |
| Duplicate tag 0 | no | `duplicate_marker` |
| Mirrored photo | no | `mirrored_layout` |
| Tag 1 far from the base tag | no | `implausible_layout` |
| Tags under 48 px | no | `low_resolution` |
| Lip in band | yes | placement supported |
| Lip shifted aside | no | `implausible_layout` and `placement_mismatch` |
| Unknown step `weld-frame` | rejected | exit 2, `unsupported_value` |
| Path escaping the fixture root | rejected | `path_rejected` |
| Claimed view `underside` | rejected | `unsupported_value` |
| Oversized or non-image bytes | rejected | `oversized_input` or `unreadable_image` |
| Grazing tag, deviation over 0.55 | no | `poor_perspective`, no angle emitted |

`python -m pytest -q` — 32 passed in about 1 second on 2026-12-04, including the demo budget and the real-photograph headline.

`python -m ruff check`, `ruff format --check`, and `python -m compileall` passed. This project does not compile its own C or C++ extension, so an address sanitizer job is not applicable. OpenCV is used as the pinned wheel.

## Domain safeguard

A repeated or loosely placed tag must not become a completion.

- Duplicate ids reject the photo before rules run.
- Co-visible tags whose center is farther than 2.6 base-tag widths are `implausible_layout`.
- A horizontal mirror is detected by decoding the flipped image and is not used as evidence.
- Images over the byte, edge, or pixel caps are rejected and are not downscaled.
- The report text says a visible tag is not proof of physical attachment.

## Trust boundary

- Session paths cannot leave the fixture root. The upload page ignores the client filename except as a sanitized id.
- Reports are written only under `--output`.
- The page binds to `127.0.0.1` and does not fetch URLs.
- No child process is launched for a check.
- CI uses `permissions: contents: read` and no secrets.
- deps.dev reported no advisory for `opencv-python-headless` 4.12.0.88 on 2026-11-23. CVE-2025-53644 affects OpenCV 4.10.0 and 4.11.0 and is fixed in 4.12.0. GHSA-m6vm-8g8v-xfjh / CVE-2019-5063 last affects the headless wheel at 4.1.0.25. Snyk listed no direct advisory for NumPy 2.2.6. This was a public-advisory lookup, not a full commercial scan.

## Wheel

`python -m build --wheel` produced `buildcoach-0.1.0-py3-none-any.whl` containing the kit, images, guide, tags, sessions, and manifest (37 fixture files). The wheel is not committed. Build it from the tag when a file artifact is needed.

## Residual limits

- A phone-camera run of the printed Desk Ledge kit was not measured. The public gallery uses three other real photographs, described at the top of this file, and does not claim a positive kit completion on them.
- View class uses the base tag's edge-length ratios, not a calibrated camera. It is a framing check for these synthetic photos.
- The far-but-parallel upright can still show a supported orientation finding. The step stays incomplete because the layout rule fails.
- No native sanitizer was run on the OpenCV wheel.

## Public photograph evidence

The measured counts for the three real photographs are at the top of this file.
Provenance and licenses are in [data sources](data-sources.md). The gallery
withholds completion on the untagged stand, and it does not treat the printed
board as a finished kit. Positive completion of the custom kit on a real
photograph of that kit has not been measured.

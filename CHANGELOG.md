# Changelog

## Unreleased

- The public gallery leads with a measurement from the three real photographs: 0 of 22 decoded tags on the printed board meet the 48 px scoring floor, and 0 of 6 kit checks complete on the two stand photographs.
- Those counts are produced by the OpenCV build and asserted in tests. The page does not hard-code them.
- The static demo uses relative asset paths so it loads at `/buildcoach/` on GitHub Pages. The ChatGPT Sites link stays as a second copy.
- `docs/validation.md` now records the real-photograph counts separately from the synthetic regression fixtures.

## 0.1.0

First working release of BuildCoach.

- Desk Ledge practice kit with three steps and original tag sheets.
- Local ArUco checks for identity, co-visible tags, relative edge angle, and placement.
- A hidden required tag requests a named view and does not complete the step.
- Disagreeing clean views request a retake. Detection area is not used to pick a winner.
- Mirrored photos, duplicate tag ids, implausible layouts, and undersized tags fail on their own.
- Command line and a loopback upload page share one report schema.
- Synthetic fixtures only. No phone-camera validation and no claim about strength or fastening.

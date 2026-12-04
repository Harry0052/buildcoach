# Foundation selection

- [OpenCV ArUco](https://docs.opencv.org/4.x/d5/dae/tutorial_aruco_detection.html)
  (Apache-2.0) stays the detection engine: actual 4x4 fiducial IDs and measured
  image corners, reproducible without a hosted model. Keep the supported
  dictionary and physical kit narrow; an unrelated stand is not the same kit.
- [NumPy](https://numpy.org/) (BSD-3-Clause) continues to handle points,
  transforms and image geometry. [pytest](https://docs.pytest.org/) (MIT) remains
  the established runner for rotation, malformed input and contradictory views.
- [Pillow](https://pillow.readthedocs.io/) (HPND) is used only to reproduce
  checksum-pinned crops without embedding source metadata. OpenCV reads the
  finished crops through BuildCoach's existing normalization and safety limits.
- [FastAPI](https://fastapi.tiangolo.com/) adds no value to a read-only public
  report and would require a runtime service. Retain the existing loopback
  upload path and use browser-native controls to display report artifacts.
- [MediaPipe](https://github.com/google-ai-edge/mediapipe) and a vision-language
  model are not needed for known printed IDs and could invent interpretations.
  The release does not claim a VLM mode. [A-Frame](https://aframe.io/) and
  [Three.js](https://threejs.org/) were not added because 2D corner evidence
  does not establish a 3D pose; the desktop evidence viewer is the supported mode.

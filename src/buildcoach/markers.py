"""ArUco detection. Identity and corners only; no pose in millimetres."""

from __future__ import annotations

from dataclasses import dataclass

import cv2
import numpy as np

from buildcoach.geometry import mean_side_px, quad_area

DICTIONARY_NAME = "DICT_4X4_50"


@dataclass(frozen=True)
class Marker:
    marker_id: int
    corners: np.ndarray
    side_px: float
    area_px: float


@dataclass(frozen=True)
class MarkerScan:
    """Decoded tags plus quads OpenCV returned and did not decode."""

    markers: list[Marker]
    rejected_candidates: int


def _dictionary():
    return cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)


def scan_markers(gray: np.ndarray) -> MarkerScan:
    """Detect tags. Rejected candidates are quads that did not decode as this dictionary."""
    if gray.ndim != 2:
        raise ValueError("detect_markers expects a grayscale image")
    detector = cv2.aruco.ArucoDetector(_dictionary(), cv2.aruco.DetectorParameters())
    corners, ids, rejected = detector.detectMarkers(gray)
    rejected_count = 0 if rejected is None else len(rejected)
    if ids is None or len(ids) == 0:
        return MarkerScan(markers=[], rejected_candidates=rejected_count)
    found: list[Marker] = []
    for index, marker_id in enumerate(ids.flatten().tolist()):
        points = np.asarray(corners[index], dtype=np.float64).reshape(4, 2)
        found.append(
            Marker(
                marker_id=int(marker_id),
                corners=points,
                side_px=mean_side_px(points),
                area_px=quad_area(points),
            )
        )
    found.sort(key=lambda marker: (marker.marker_id, marker.corners[0, 0], marker.corners[0, 1]))
    return MarkerScan(markers=found, rejected_candidates=rejected_count)


def detect_markers(gray: np.ndarray) -> list[Marker]:
    """Return detections in a stable order: id, then top-left x, then y."""
    return scan_markers(gray).markers

"""
Lab 9 / 01: Lane line pipeline

WHAT THIS TEACHES (textbook §8 and pipeline integration):
    A full classical CV pipeline can detect lane-like structures by chaining smoothing,
    edge detection, region selection, and line voting.

WHAT YOU SEE:
    Three windows: original with ROI outline, Canny edges masked by ROI, and final lane segments.

OPENCV NOTES:
    HoughLinesP returns line segments as endpoint pairs; tune thresholds per scene.
"""

import cv2
from pathlib import Path
import numpy as np

LIME = (0, 245, 196)

img_path = Path(__file__).resolve().parent / '..' / 'data' / 'highway2.jpg'
img = cv2.imread(str(img_path))
if img is None:
    raise FileNotFoundError('Could not load ../data/highway2.jpg. Run from inside lab09_capstone_lane_lines/.')

h, w = img.shape[:2]
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (5, 5), 0)
edges = cv2.Canny(blur, 60, 150)

# textbook §8 ROI idea: restrict computation to road region
roi = np.array([
    [int(0.10 * w), int(0.95 * h)],
    [int(0.42 * w), int(0.62 * h)],
    [int(0.58 * w), int(0.62 * h)],
    [int(0.90 * w), int(0.95 * h)],
], dtype=np.int32)

mask = np.zeros_like(edges)
cv2.fillPoly(mask, [roi], 255)
edges_roi = cv2.bitwise_and(edges, mask)

lines = cv2.HoughLinesP(
    edges_roi,
    rho=1,
    theta=np.pi / 180,
    threshold=40,
    minLineLength=40,
    maxLineGap=80,
)

overlay_roi = img.copy()
cv2.polylines(overlay_roi, [roi], isClosed=True, color=LIME, thickness=2)

final = img.copy()
count = 0
if lines is not None:
    for seg in lines:
        x1, y1, x2, y2 = seg[0]
        cv2.line(final, (x1, y1), (x2, y2), LIME, 3)
        count += 1

print(f'Detected lane-like line segments: {count}')
print('Pipeline: gray -> Gaussian blur -> Canny -> trapezoid ROI -> HoughLinesP')

cv2.imshow('Lab09-01 Original with ROI', overlay_roi)
cv2.imshow('Lab09-01 Edges in ROI', edges_roi)
cv2.imshow('Lab09-01 Final lanes', final)

print("Press 'q' to quit.")
while True:
    if cv2.waitKey(20) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows()

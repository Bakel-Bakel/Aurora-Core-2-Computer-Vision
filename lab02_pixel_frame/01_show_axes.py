"""
Lab 2 / 01: Show image axes

WHAT THIS TEACHES (textbook §3):
    Image coordinates use u to the right and v downward, unlike many math plots.
    This script annotates corners and axes directly on the image.

WHAT YOU SEE:
    Lime arrows and labels for u and v, plus marked origin and bottom-right coordinates.

OPENCV NOTES:
    OpenCV drawing functions take points in (x, y) order, corresponding to (u, v).
"""

import cv2
from pathlib import Path

LIME = (0, 245, 196)

img_path = Path(__file__).resolve().parent / '..' / 'data' / 'highway3.jpg'
img = cv2.imread(str(img_path))
if img is None:
    raise FileNotFoundError('Could not load ../data/highway3.jpg. Run from inside lab02_pixel_frame/.')

h, w = img.shape[:2]
canvas = img.copy()

cv2.arrowedLine(canvas, (20, 20), (220, 20), LIME, 2, tipLength=0.07)
cv2.putText(canvas, 'u (column)', (230, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.6, LIME, 2)

cv2.arrowedLine(canvas, (20, 20), (20, 220), LIME, 2, tipLength=0.07)
cv2.putText(canvas, 'v (row, points DOWN)', (30, 205), cv2.FONT_HERSHEY_SIMPLEX, 0.55, LIME, 2)

cv2.circle(canvas, (0, 0), 6, LIME, -1)
cv2.putText(canvas, '(0,0)', (10, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.6, LIME, 2)

cv2.circle(canvas, (w - 1, h - 1), 6, LIME, -1)
cv2.putText(canvas, f'({w-1},{h-1})', (max(10, w - 180), h - 12), cv2.FONT_HERSHEY_SIMPLEX, 0.6, LIME, 2)

# textbook §3 coordinate frame summary
print(f'Top-left corner: (u, v) = (0, 0)')
print(f'Top-right corner: (u, v) = ({w-1}, 0)')
print(f'Bottom-left corner: (u, v) = (0, {h-1})')
print(f'Bottom-right corner: (u, v) = ({w-1}, {h-1})')
print('Notice: v increases as you move downward in the image.')

cv2.imshow('Lab02-01 Pixel Axes', canvas)
print("Press 'q' to quit.")
while True:
    if cv2.waitKey(20) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows()

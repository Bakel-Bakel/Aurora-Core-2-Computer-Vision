"""
Lab 1 / 01: Load and show

WHAT THIS TEACHES (textbook §2):
    A digital image is a numeric tensor with shape (H, W, C) and fixed storage cost.
    This script ties the textbook memory formula to a real image loaded by OpenCV.

WHAT YOU SEE:
    The source image displayed in a window, with terminal output for shape, dtype,
    pixel count, and byte-cost estimate.

OPENCV NOTES:
    cv2.imread returns BGR uint8 by default, so each channel is one byte.
"""

import cv2
from pathlib import Path


img_path = Path(__file__).resolve().parent / '..' / 'data' / 'cars2.jpg'
img = cv2.imread(str(img_path))
if img is None:
    raise FileNotFoundError('Could not load ../data/cars1.jpg. Run from inside lab01_image_basics/.')

h, w, c = img.shape
bits_per_channel = 8
bytes_est = w * h * c * (bits_per_channel // 8)

# textbook §2 memory formula: bytes = W * H * C * (b/8)
print(f'Image loaded: {img_path}')
print(f'Shape (H, W, C): {img.shape}')
print(f'dtype: {img.dtype}')
print(f'Total pixels (W*H): {w*h}')
print(f'Estimated memory bytes: {bytes_est}')
print(f'Estimated memory MiB: {bytes_est / (1024*1024):.3f}')
print("Press 'q' in the image window to quit.")

try:
    cv2.imshow('Lab01-01 Load and Show', img)
except cv2.error as exc:
    print('OpenCV HighGUI is unavailable on this system, so windows cannot be displayed.')
    print('Install GUI-enabled OpenCV dependencies (e.g., GTK) or run in a desktop session.')
    raise SystemExit(0) from exc

while True:
    if cv2.waitKey(20) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows()

"""
Lab 7 / 03: Custom 3x3 kernels

WHAT THIS TEACHES (textbook §7):
    The same convolution operation produces very different effects depending on kernel weights.
    Kernel design controls smoothing, sharpening, embossing, and edge emphasis.

WHAT YOU SEE:
    Interactive output that switches among five named kernels.

OPENCV NOTES:
    Keep kernel values in float for predictable filter behavior.
"""

import cv2
from pathlib import Path
import numpy as np

img_path = Path(__file__).resolve().parent / '..' / 'data' / 'cars2.jpg'
img = cv2.imread(str(img_path))
if img is None:
    raise FileNotFoundError('Could not load ../data/cars2.jpg. Run from inside lab07_kernels_convolution/.')

kernels = [
    ('identity', np.array([[0, 0, 0], [0, 1, 0], [0, 0, 0]], dtype=np.float32)),
    ('box blur', np.ones((3, 3), dtype=np.float32) / 9.0),
    ('sharpen', np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]], dtype=np.float32)),
    ('emboss', np.array([[-2, -1, 0], [-1, 1, 1], [0, 1, 2]], dtype=np.float32)),
    ('edge', np.array([[-1, -1, -1], [-1, 8, -1], [-1, -1, -1]], dtype=np.float32)),
]
current_idx = -1


def update(_=None):
    global current_idx
    idx = cv2.getTrackbarPos('kernel', 'Lab07-03 Custom Kernel')
    idx = min(idx, len(kernels) - 1)
    name, k = kernels[idx]
    out = cv2.filter2D(img, -1, k)
    cv2.imshow('Lab07-03 Custom Kernel', out)
    if idx != current_idx:
        current_idx = idx
        print(f'Active kernel: {name}')
        print(k)


cv2.namedWindow('Lab07-03 Custom Kernel')
cv2.createTrackbar('kernel', 'Lab07-03 Custom Kernel', 0, len(kernels) - 1, update)
update()

# textbook §7: same convolution sum, different weight matrix
print('Move slider to switch kernels and observe effect changes.')
print("Press 'q' to quit.")

while True:
    if cv2.waitKey(20) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows()

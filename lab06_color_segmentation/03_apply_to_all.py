"""
Lab 6 / 03: Apply orange detector to all images

WHAT THIS TEACHES (textbook §6.3):
    A single color rule behaves differently across scenes and lighting.
    Batch evaluation helps reveal false positives and context sensitivity.

WHAT YOU SEE:
    For each image in ../data, a side-by-side original and masked result.

OPENCV NOTES:
    Iterating fixed files is enough for this lecture and avoids camera variability.
"""

import cv2
import numpy as np
from pathlib import Path

lower = np.array([0, 60, 60], dtype=np.uint8)
upper = np.array([25, 255, 255], dtype=np.uint8)
data_dir = Path(__file__).resolve().parent / '..' / 'data'

names = sorted([p.name for p in data_dir.glob('*.jpg')])
if not names:
    raise FileNotFoundError('No .jpg files found in ../data. Run from inside lab06_color_segmentation/.')

print('Image              | Orange-pixel %')
print('------------------ | --------------')

for name in names:
    path = data_dir / name
    img = cv2.imread(str(path))
    if img is None:
        continue
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, lower, upper)
    masked = cv2.bitwise_and(img, img, mask=mask)
    ratio = 100.0 * np.count_nonzero(mask) / mask.size
    print(f'{name:<18} | {ratio:>12.2f}')

    panel = np.hstack([img, masked])
    cv2.imshow(f'Lab06-03 {name}: original | masked', panel)

# textbook §6.3: color-only thresholds need additional constraints for robust detection
print('Question: Why does sunset/highlighted road match many pixels? Why do red objects also match?')
print("Press 'q' to quit after reviewing windows.")

while True:
    if cv2.waitKey(20) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows()

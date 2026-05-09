"""
Lab 4 / 01: Resolution demo

WHAT THIS TEACHES (textbook §5):
    Resolution directly controls pixel count, detail, and storage requirements.
    Downsampling preserves global scene structure while discarding fine details.

WHAT YOU SEE:
    Full, 1/2, 1/4, and 1/8 resolution windows for the same scene.

OPENCV NOTES:
    INTER_AREA is generally preferred for shrinking images.
"""

import cv2
from pathlib import Path

img_path = Path(__file__).resolve().parent / '..' / 'data' / 'highway3.jpg'
img = cv2.imread(str(img_path))
if img is None:
    raise FileNotFoundError('Could not load ../data/highway3.jpg. Run from inside lab04_resolution_video/.')

h, w = img.shape[:2]
scales = [1, 2, 4, 8]

print('Scale | Width | Height | Pixels | Estimated bytes (3x8-bit)')
print('----- | ----- | ------ | ------ | -------------------------')

for s in scales:
    ww = max(1, w // s)
    hh = max(1, h // s)
    resized = cv2.resize(img, (ww, hh), interpolation=cv2.INTER_AREA)
    pixels = ww * hh
    bytes_est = pixels * 3
    print(f'1/{s:>1}   | {ww:>5} | {hh:>6} | {pixels:>6} | {bytes_est:>9}')
    cv2.imshow(f'Lab04-01 Resolution 1/{s}', resized)

# textbook §5 trade-off: fewer pixels -> less detail and memory
print('At low resolution you still see road context, but lose fine details such as plate text.')
print("Press 'q' to quit.")

while True:
    if cv2.waitKey(20) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows()

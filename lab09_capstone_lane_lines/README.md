# Lab 09 - Capstone: Lane Line Detection

By the end of this lab, you will run a complete traditional lane-detection pipeline: grayscale -> blur -> Canny -> ROI mask -> Hough line segments.

This baseline is intentionally naive. It does **not** include:
- polynomial lane fitting for curved roads,
- temporal smoothing across frames,
- camera-to-ground projection.

Lecture 2 introduces pinhole-camera geometry to address projection and metric interpretation.

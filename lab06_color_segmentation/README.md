# Lab 06 - Color Segmentation (Cone Detector)

By the end of this lab, you will segment an orange-like HSV range, tune it interactively, and test the same detector across all images.

Important caveat: the cones in `cars1.jpg` are partly desaturated by lighting. Wide HSV bounds will catch cones *and* other reddish objects (fire truck, brake lights). That is intentional: HSV alone is not enough for robust AV perception without shape/size/location constraints.

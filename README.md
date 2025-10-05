Visionary 2 – Computer Vision with OpenCV
Overview

Visionary 2 is a hands-on collection of Python programs to explore computer vision concepts using OpenCV.
The projects include:

Image manipulation & annotation

Edge detection & filtering

Fun filters and effects

Real-time face tracking

People detection in videos or webcam feeds

This repository is perfect for beginners and intermediate learners to practice image processing and computer vision techniques.

Table of Contents

Installation

Usage

Projects Included

File Descriptions

Dependencies

License

Installation

Clone the repository:

git clone https://github.com/yourusername/visionary2.git
cd visionary2


Install required packages:

pip install opencv-python numpy


Ensure sample images (sample.jpg) are in the same folder as your scripts, or change the file paths in the scripts.

Usage

Run any program using Python 3:

python intro_computer_vision_opencv.py
python image_manipulation_basics.py
python image_annotation_opencv.py
python edge_detection_filtering.py
python fun_with_filters.py
python real_time_face_tracking.py
python people_detection_opencv.py


For real-time programs (real_time_face_tracking.py and people_detection_opencv.py), your webcam must be connected.

Press q to quit the webcam window.

Projects Included
Program	Description
intro_computer_vision_opencv.py	Read, display, and save images. Learn basic OpenCV functions.
image_manipulation_basics.py	Resize, rotate, flip, and convert images to grayscale.
image_annotation_opencv.py	Draw rectangles, circles, lines, and add text to images.
edge_detection_filtering.py	Apply Gaussian blur and Canny edge detection.
fun_with_filters.py	Apply creative filters: inverted, sepia, and cartoon effects.
real_time_face_tracking.py	Detect and track faces in real time using Haar Cascades.
people_detection_opencv.py	Detect people using HOG + SVM detector in videos or webcam.
Dependencies

Python 3.x

OpenCV (opencv-python)

NumPy (numpy)

Install with:

pip install opencv-python numpy

Tips

Always work in a folder with images required for testing.

For real-time detection, make sure your webcam is functional.

Resize images or video frames if your system is slow.

License

This repository is open-source and free to use for learning and educational purposes.
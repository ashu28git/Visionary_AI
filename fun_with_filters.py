# Fun with Filters using OpenCV
# -----------------------------
# Try different filters like sepia, cartoon, and inverted effects.

import cv2
import numpy as np

# Load an image
img = cv2.imread('sample.jpg')

# 1. Inverted (Negative) Filter
inverted = cv2.bitwise_not(img)

# 2. Sepia Filter
sepia_filter = np.array([[0.272, 0.534, 0.131],
                         [0.349, 0.686, 0.168],
                         [0.393, 0.769, 0.189]])
sepia = cv2.transform(img, sepia_filter)

# 3. Cartoon Effect
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur = cv2.medianBlur(gray, 5)
edges = cv2.adaptiveThreshold(blur, 255,
                              cv2.ADAPTIVE_THRESH_MEAN_C,
                              cv2.THRESH_BINARY, 9, 9)
color = cv2.bilateralFilter(img, 9, 300, 300)
cartoon = cv2.bitwise_and(color, color, mask=edges)

# Display all filters
cv2.imshow('Original', img)
cv2.imshow('Inverted', inverted)
cv2.imshow('Sepia', sepia)
cv2.imshow('Cartoon', cartoon)

cv2.waitKey(0)
cv2.destroyAllWindows()

# Edge Detection & Filtering with OpenCV
# --------------------------------------
# Demonstrates blurring and edge detection.

import cv2

# Load image in grayscale
img = cv2.imread('sample.jpg', cv2.IMREAD_GRAYSCALE)

# Apply Gaussian Blur
blur = cv2.GaussianBlur(img, (5, 5), 0)

# Apply Canny Edge Detection
edges = cv2.Canny(blur, 100, 200)

# Display results
cv2.imshow('Original', img)
cv2.imshow('Blurred', blur)
cv2.imshow('Edges', edges)

cv2.waitKey(0)
cv2.destroyAllWindows()

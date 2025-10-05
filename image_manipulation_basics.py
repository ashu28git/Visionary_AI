# Basics of Image Manipulation using OpenCV
# -----------------------------------------
# This script demonstrates resizing, rotation, color conversion, and flipping.

import cv2

# Load an image
img = cv2.imread('sample.jpg')

# Resize the image
resized = cv2.resize(img, (300, 300))

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Rotate the image (90 degrees)
rotated = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

# Flip the image horizontally
flipped = cv2.flip(img, 1)

# Display all manipulations
cv2.imshow('Original', img)
cv2.imshow('Resized', resized)
cv2.imshow('Gray', gray)
cv2.imshow('Rotated', rotated)
cv2.imshow('Flipped', flipped)

cv2.waitKey(0)
cv2.destroyAllWindows()

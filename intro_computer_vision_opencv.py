# Introduction to Computer Vision & OpenCV
# ----------------------------------------
# This script reads, displays, and saves an image using OpenCV.

import cv2

# Load an image (make sure to have an image file named 'sample.jpg' in the same folder)
image = cv2.imread('sample.jpg')

# Display the image in a window
cv2.imshow('Original Image', image)

# Print basic image information
print("Image Shape (Height, Width, Channels):", image.shape)
print("Image Data Type:", image.dtype)

# Save a copy of the image
cv2.imwrite('copy_sample.jpg', image)

# Wait until a key is pressed, then close windows
cv2.waitKey(0)
cv2.destroyAllWindows()

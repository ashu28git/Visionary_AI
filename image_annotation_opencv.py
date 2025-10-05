# Image Annotation with OpenCV
# ----------------------------
# Add text, shapes, and lines to images.

import cv2

# Load an image
img = cv2.imread('sample.jpg')

# Draw a rectangle (top-left corner (50,50), bottom-right corner (250,250))
cv2.rectangle(img, (50, 50), (250, 250), (0, 255, 0), 3)

# Draw a circle (center (150,150), radius 50)
cv2.circle(img, (150, 150), 50, (255, 0, 0), -1)

# Draw a line (from (0,0) to (300,300))
cv2.line(img, (0, 0), (300, 300), (0, 0, 255), 2)

# Add text
cv2.putText(img, 'OpenCV Rocks!', (50, 400),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

# Display result
cv2.imshow('Annotated Image', img)
cv2.waitKey(0)
cv2.destroyAllWindows()

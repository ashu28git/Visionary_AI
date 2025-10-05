# People Detection with OpenCV
# ----------------------------
# Detects humans using Histogram of Oriented Gradients (HOG) + SVM method.
# Requirements: pip install opencv-python

import cv2

# Initialize the HOG descriptor/person detector
hog = cv2.HOGDescriptor()
hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())

# Start webcam or video file
# Replace 0 with a filename like 'video.mp4' if needed
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Cannot open camera or video file.")
    exit()

print("🚶 People Detection started. Press 'q' to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Resize for faster detection
    frame = cv2.resize(frame, (640, 480))

    # Detect people in the frame
    people, _ = hog.detectMultiScale(frame, winStride=(8, 8))

    # Draw rectangles around people
    for (x, y, w, h) in people:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)

    # Display people count
    count = len(people)
    cv2.putText(frame, f'People Detected: {count}', (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

    # Show the frame
    cv2.imshow('People Detection', frame)

    # Exit on pressing 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
print("🔚 People detection stopped.")

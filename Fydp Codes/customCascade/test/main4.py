import cv2
import numpy as np

# Load your custom Haar Cascade
cascade_path = 'potdetector.xml'  # Update with your custom cascade path
custom_cascade = cv2.CascadeClassifier(cascade_path)

# Check if the cascade has loaded correctly
if custom_cascade.empty():
    raise IOError("Failed to load custom Haar Cascade.")

# Start video capture from the webcam
cap = cv2.VideoCapture(1)  # 0 for the default camera; change if needed

# Adjust detection sensitivity parameters
scale_factor = 2  # Lower value for higher sensitivity
min_neighbors = 10    # Lower value for higher sensitivity

while True:
    # Capture frame-by-frame
    ret, frame = cap.read()

    if not ret:
        print("Failed to grab frame")
        break

    # Convert the frame to grayscale
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Convert the frame to BMP format (in memory)
    is_success, bmp_frame = cv2.imencode('.bmp', gray_frame)

    # Decode BMP back to an image for detection
    bmp_image = cv2.imdecode(bmp_frame, cv2.IMREAD_GRAYSCALE)

    # Detect objects using the custom cascade on the BMP image
    objects = custom_cascade.detectMultiScale(bmp_image, scaleFactor=scale_factor, minNeighbors=min_neighbors)

    # Draw rectangles around detected objects in the original frame
    for (x, y, w, h) in objects:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)

    # Display the resulting frame
    cv2.imshow('Detected Objects', frame)

    # Break the loop if 'q' is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the capture and close windows
cap.release()
cv2.destroyAllWindows()

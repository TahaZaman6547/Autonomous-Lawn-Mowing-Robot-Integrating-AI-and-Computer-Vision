import cv2
import numpy as np
import time

def nothing(x):
    pass

# Load video
cap = cv2.VideoCapture("VID_20250510_221731.mp4")
if not cap.isOpened():
    print("Error: Cannot open video file.")
    exit()

# Create trackbars window
cv2.namedWindow("Trackbars")
cv2.resizeWindow("Trackbars", 400, 300)

# Create HSV trackbars
cv2.createTrackbar("Hue Min", "Trackbars", 99, 179, nothing)
cv2.createTrackbar("Hue Max", "Trackbars", 138, 179, nothing)
cv2.createTrackbar("Sat Min", "Trackbars", 147, 255, nothing)
cv2.createTrackbar("Sat Max", "Trackbars", 255, 255, nothing)
cv2.createTrackbar("Val Min", "Trackbars", 70, 255, nothing)
cv2.createTrackbar("Val Max", "Trackbars", 255, 255, nothing)

# Start time for FPS
prev_time = time.time()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Video ended or can't read frame.")
        break

    frame = cv2.resize(frame, (640, 480))
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Get HSV values from trackbars
    h_min = cv2.getTrackbarPos("Hue Min", "Trackbars")
    h_max = cv2.getTrackbarPos("Hue Max", "Trackbars")
    s_min = cv2.getTrackbarPos("Sat Min", "Trackbars")
    s_max = cv2.getTrackbarPos("Sat Max", "Trackbars")
    v_min = cv2.getTrackbarPos("Val Min", "Trackbars")
    v_max = cv2.getTrackbarPos("Val Max", "Trackbars")

    lower = np.array([h_min, s_min, v_min])
    upper = np.array([h_max, s_max, v_max])

    # Create mask and result
    mask = cv2.inRange(hsv, lower, upper)
    result = cv2.bitwise_and(frame, frame, mask=mask)

    # Calculate and display FPS
    current_time = time.time()
    time_diff = current_time - prev_time
    prev_time = current_time

    if time_diff == 0:
        fps = 0
    else:
        fps = 1.0 / time_diff


    cv2.putText(result, f'FPS: {int(fps)}', (10, 30), 
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    # Show images
    cv2.imshow("Original", frame)
    cv2.imshow("Mask", mask)
    cv2.imshow("Filtered Result", result)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

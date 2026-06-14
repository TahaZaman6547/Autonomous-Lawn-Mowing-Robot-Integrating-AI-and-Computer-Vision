import cv2
import numpy as np
import time

def nothing(x):
    pass

# Create a window for trackbars
cv2.namedWindow("Trackbars")
cv2.resizeWindow("Trackbars", 400, 250)

# Create trackbars for color range adjustment
cv2.createTrackbar("Low H", "Trackbars", 25, 179, nothing)
cv2.createTrackbar("High H", "Trackbars", 90, 179, nothing)
cv2.createTrackbar("Low S", "Trackbars", 40, 255, nothing)
cv2.createTrackbar("High S", "Trackbars", 255, 255, nothing)
cv2.createTrackbar("Low V", "Trackbars", 40, 255, nothing)
cv2.createTrackbar("High V", "Trackbars", 255, 255, nothing)

cap = cv2.VideoCapture("sample0.mp4")  # Open sample video file

prev_time = time.time()
fps = 0  # Initialize FPS variable

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Get frame dimensions
    height, width, _ = frame.shape

    # Define the ROI (bottom center, 50% of the area)
    roi_top = height // 2
    roi_bottom = height
    roi_left = width // 4
    roi_right = 3 * width // 4
    roi = frame[roi_top:roi_bottom, roi_left:roi_right]

    hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)

    # Get trackbar values
    lh = cv2.getTrackbarPos("Low H", "Trackbars")
    hh = cv2.getTrackbarPos("High H", "Trackbars")
    ls = cv2.getTrackbarPos("Low S", "Trackbars")
    hs = cv2.getTrackbarPos("High S", "Trackbars")
    lv = cv2.getTrackbarPos("Low V", "Trackbars")
    hv = cv2.getTrackbarPos("High V", "Trackbars")

    lower_bound = np.array([lh, ls, lv])
    upper_bound = np.array([hh, hs, hv])

    mask = cv2.inRange(hsv, lower_bound, upper_bound)
    result = cv2.bitwise_and(roi, roi, mask=mask)

    # Count grass pixels in the ROI
    total_pixels = mask.size
    detected_pixels = cv2.countNonZero(mask)
    grass_percentage = (detected_pixels / total_pixels) * 100

    # Overlay the ROI mask on the original frame
    frame[roi_top:roi_bottom, roi_left:roi_right] = result

    # Draw ROI box
    cv2.rectangle(frame, (roi_left, roi_top), (roi_right, roi_bottom), (0, 255, 0), 2)

    # Calculate FPS (Avoid division by zero)
    curr_time = time.time()
    time_diff = curr_time - prev_time
    if time_diff > 0:
        fps = 1 / time_diff
    prev_time = curr_time

    # Display FPS on the frame
    cv2.putText(frame, f"FPS: {int(fps)}", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    # Display grass detection percentage
    cv2.putText(frame, f"Grass: {grass_percentage:.2f}%", (roi_left, roi_top - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    cv2.imshow("Original with ROI", frame)
    cv2.imshow("ROI Mask", mask)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

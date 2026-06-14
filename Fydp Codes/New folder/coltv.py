import cv2
import numpy as np

def empty(a):
    pass

# Load video file (or use cap = cv2.VideoCapture(0) for webcam)
cap = cv2.VideoCapture("640_2025-04-22_15-31-18.mp4")

# Optional: Set resolution
cap.set(3, 640)
cap.set(4, 480)

# Create trackbars window
cv2.namedWindow("HSV Trackbars")
cv2.resizeWindow("HSV Trackbars", 640, 240)

# Create HSV trackbars
cv2.createTrackbar("Hue Min", "HSV Trackbars", 73, 179, empty)
cv2.createTrackbar("Hue Max", "HSV Trackbars", 179, 179, empty)
cv2.createTrackbar("Sat Min", "HSV Trackbars", 0, 255, empty)
cv2.createTrackbar("Sat Max", "HSV Trackbars", 255, 255, empty)
cv2.createTrackbar("Val Min", "HSV Trackbars", 150, 255, empty)
cv2.createTrackbar("Val Max", "HSV Trackbars", 255, 255, empty)

MIN_AREA = 4000  # Filter out objects with area < 4000

while True:
    success, frame = cap.read()
    if not success:
        break

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Read HSV values from trackbars
    h_min = cv2.getTrackbarPos("Hue Min", "HSV Trackbars")
    h_max = cv2.getTrackbarPos("Hue Max", "HSV Trackbars")
    s_min = cv2.getTrackbarPos("Sat Min", "HSV Trackbars")
    s_max = cv2.getTrackbarPos("Sat Max", "HSV Trackbars")
    v_min = cv2.getTrackbarPos("Val Min", "HSV Trackbars")
    v_max = cv2.getTrackbarPos("Val Max", "HSV Trackbars")

    # Create HSV mask
    lower = np.array([85, 100, 100])   # Increased Sat min from 50 → 100
    upper = np.array([105, 255, 255])

    mask = cv2.inRange(hsv, lower, upper)

    # Find contours
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    filtered_mask = np.zeros_like(mask)
    frame_with_boxes = frame.copy()

    # Get largest contour above MIN_AREA
    largest_contour = None
    max_area = MIN_AREA

    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area > max_area:
            largest_contour = cnt
            max_area = area

    # Draw only if a valid large contour is found
    if largest_contour is not None:
        cv2.drawContours(filtered_mask, [largest_contour], -1, 255, cv2.FILLED)
        x, y, w, h = cv2.boundingRect(largest_contour)
        cv2.rectangle(frame_with_boxes, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.putText(frame_with_boxes, f"Area: {int(max_area)}", (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

    # Apply mask
    result = cv2.bitwise_and(frame, frame, mask=filtered_mask)

    # Show results
    cv2.imshow("Largest Object Only", frame_with_boxes)
    cv2.imshow("Filtered Mask", filtered_mask)
    cv2.imshow("Filtered Result", result)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

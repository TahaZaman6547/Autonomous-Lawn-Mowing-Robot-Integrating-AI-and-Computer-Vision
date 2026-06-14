import cv2
import numpy as np

# Callback function for trackbars (it does nothing but is required by OpenCV)
def nothing(x):
    pass

# Initialize the webcam (use 0 for the default webcam)
cap = cv2.VideoCapture(0)

# Create a window for trackbars
cv2.namedWindow('Trackbars')

# Create trackbars for adjusting HSV range for green color
cv2.createTrackbar('H_min', 'Trackbars', 52, 179, nothing)  # Hue range: 0 to 179
cv2.createTrackbar('S_min', 'Trackbars', 122, 255, nothing)  # Saturation range: 0 to 255
cv2.createTrackbar('V_min', 'Trackbars', 50, 255, nothing)  # Value range: 0 to 255
cv2.createTrackbar('H_max', 'Trackbars', 80, 179, nothing)  # Hue range: 0 to 179
cv2.createTrackbar('S_max', 'Trackbars', 255, 255, nothing)  # Saturation range: 0 to 255
cv2.createTrackbar('V_max', 'Trackbars', 255, 255, nothing)  # Value range: 0 to 255

while True:
    # Capture the frame
    ret, frame = cap.read()
    if not ret:
        break
    
    # Get the current positions of the trackbars
    h_min = cv2.getTrackbarPos('H_min', 'Trackbars')
    s_min = cv2.getTrackbarPos('S_min', 'Trackbars')
    v_min = cv2.getTrackbarPos('V_min', 'Trackbars')
    h_max = cv2.getTrackbarPos('H_max', 'Trackbars')
    s_max = cv2.getTrackbarPos('S_max', 'Trackbars')
    v_max = cv2.getTrackbarPos('V_max', 'Trackbars')

    # Define the lower and upper bounds of the green color based on trackbar values
    lower_green = np.array([h_min, s_min, v_min])
    upper_green = np.array([h_max, s_max, v_max])

    # Convert the frame to HSV
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Create a mask for the selected green color range
    mask = cv2.inRange(hsv, lower_green, upper_green)

    # Bitwise AND the mask and the frame to get only the green areas
    result = cv2.bitwise_and(frame, frame, mask=mask)

    # Find contours of the green areas
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # Draw contours on the original frame
    for contour in contours:
        if cv2.contourArea(contour) > 500:  # Filter out small contours
            cv2.drawContours(frame, [contour], -1, (0, 255, 0), 2)

    # Calculate FPS
    fps = cap.get(cv2.CAP_PROP_FPS)

    # Display the FPS on the frame
    cv2.putText(frame, f"FPS: {fps:.2f}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    # Show the result in a window
    cv2.imshow("Green Color Tracking", frame)

    # Exit on 'q' key press
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the webcam and close the window
cap.release()
cv2.destroyAllWindows()

import cv2
import numpy as np
import requests
import time

cap = cv2.VideoCapture("640_2025-04-22_15-30-05.mp4")
prev_state = ""
paused = False
req = False

def nothing(x):
    pass

# Create trackbars for HSV thresholding
cv2.namedWindow("Trackbars", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Trackbars", 400, 600)

# Green
cv2.createTrackbar('LH', 'Trackbars', 36, 179, nothing)
cv2.createTrackbar('LS', 'Trackbars', 30, 255, nothing)
cv2.createTrackbar('LV', 'Trackbars', 70, 255, nothing)
cv2.createTrackbar('UH', 'Trackbars', 89, 179, nothing)
cv2.createTrackbar('US', 'Trackbars', 157, 255, nothing)
cv2.createTrackbar('UV', 'Trackbars', 255, 255, nothing)

# White
cv2.createTrackbar('WLH', 'Trackbars', 55, 179, nothing)
cv2.createTrackbar('WLS', 'Trackbars', 0, 255, nothing)
cv2.createTrackbar('WLV', 'Trackbars', 200, 255, nothing)
cv2.createTrackbar('WUH', 'Trackbars', 179, 179, nothing)
cv2.createTrackbar('WUS', 'Trackbars', 30, 255, nothing)
cv2.createTrackbar('WUV', 'Trackbars', 255, 255, nothing)

# Threshold to trigger boundary alert
white_threshold = 25  # percentage

while True:
    if not paused:
        ret, frame = cap.read()
        if not ret:
            break

    height, width, _ = frame.shape
    roi_top = 150
    roi_bottom = height
    roi_left = width // 4
    roi_right = 3 * width // 4
    roi = frame[roi_top:roi_bottom, roi_left:roi_right]
    time.sleep(0.1)

    hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)

    # Trackbar values
    l_h = cv2.getTrackbarPos("LH", "Trackbars")
    l_s = cv2.getTrackbarPos("LS", "Trackbars")
    l_v = cv2.getTrackbarPos("LV", "Trackbars")
    u_h = cv2.getTrackbarPos("UH", "Trackbars")
    u_s = cv2.getTrackbarPos("US", "Trackbars")
    u_v = cv2.getTrackbarPos("UV", "Trackbars")

    wl_h = cv2.getTrackbarPos("WLH", "Trackbars")
    wl_s = cv2.getTrackbarPos("WLS", "Trackbars")
    wl_v = cv2.getTrackbarPos("WLV", "Trackbars")
    wu_h = cv2.getTrackbarPos("WUH", "Trackbars")
    wu_s = cv2.getTrackbarPos("WUS", "Trackbars")
    wu_v = cv2.getTrackbarPos("WUV", "Trackbars")

    lower_green = np.array([l_h, l_s, l_v])
    upper_green = np.array([u_h, u_s, u_v])
    grass_mask = cv2.inRange(hsv, lower_green, upper_green)

    lower_white = np.array([wl_h, wl_s, wl_v])
    upper_white = np.array([wu_h, wu_s, wu_v])
    white_mask = cv2.inRange(hsv, lower_white, upper_white)

    mid = grass_mask.shape[1] // 2
    roi_height = grass_mask.shape[0]
    h_third = roi_height // 3

    left_grass = grass_mask[h_third:, :mid]
    right_grass = grass_mask[h_third:, mid:]
    left_white = white_mask[:h_third, :mid]
    right_white = white_mask[:h_third, mid:]

    left_grass_percent = (cv2.countNonZero(left_grass) / left_grass.size) * 100
    right_grass_percent = (cv2.countNonZero(right_grass) / right_grass.size) * 100
    left_white_percent = (cv2.countNonZero(left_white) / left_white.size) * 100
    right_white_percent = (cv2.countNonZero(right_white) / right_white.size) * 100

    result = cv2.bitwise_and(roi, roi, mask=grass_mask)
    result_white = cv2.bitwise_and(roi, roi, mask=white_mask)
    combined_result = cv2.addWeighted(result, 1, result_white, 1, 0)
    frame[roi_top:roi_bottom, roi_left:roi_right] = combined_result

    # Draw ROIs
    cv2.rectangle(frame, (roi_left, roi_top), (roi_right, roi_bottom), (0, 255, 0), 2)
    cv2.line(frame, (roi_left + mid, roi_top), (roi_left + mid, roi_bottom), (255, 255, 0), 2)
    cv2.line(frame, (roi_left, roi_top + h_third), (roi_right, roi_top + h_third), (255, 255, 255), 2)

    default_color = (0, 255, 255)
    highlight_color = (0, 255, 0)
    red_color = (0, 0, 255)
    left_grass_color = default_color
    right_grass_color = default_color
    left_white_color = (255, 255, 255)
    right_white_color = (255, 255, 255)

    current_state = ""
    if left_grass_percent > 30 and right_grass_percent > 30:
        current_state = "F"
    elif left_grass_percent < 8 and right_grass_percent < 8:
        current_state = "S"
    elif 8 < left_grass_percent < 30 or 8 < right_grass_percent < 30:
        if left_grass_percent > right_grass_percent:
            current_state = "L"
            left_grass_color = highlight_color
        elif right_grass_percent > left_grass_percent:
            current_state = "R"
            right_grass_color = highlight_color

    if current_state and current_state != prev_state:
        try:
            if req:
                requests.get(f"http://192.168.4.1?State={current_state}", timeout=0.5)
                print(f"Sent: {current_state}")
            prev_state = current_state
        except requests.exceptions.RequestException as e:
            print("Failed to send request:", e)

    # Boundary Detection Logic
    boundary_detected = False
    if (left_white_percent > white_threshold or right_white_percent > white_threshold):
        if abs(left_white_percent - right_white_percent) > 5:
            if left_white_percent > right_white_percent:
                left_white_color = red_color
            else:
                right_white_color = red_color
            boundary_detected = True

    # Display percentages
    cv2.putText(frame, f"L-G: {left_grass_percent:.1f}%", (roi_left + 10, roi_top - 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, left_grass_color, 2)
    cv2.putText(frame, f"R-G: {right_grass_percent:.1f}%", (roi_left + mid + 10, roi_top - 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, right_grass_color, 2)
    cv2.putText(frame, f"L-W: {left_white_percent:.1f}%", (roi_left + 10, roi_top - 15),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, left_white_color, 2)
    cv2.putText(frame, f"R-W: {right_white_percent:.1f}%", (roi_left + mid + 10, roi_top - 15),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, right_white_color, 2)

    # Show "Boundary Detected" alert
    if boundary_detected:
        cv2.putText(frame, "Boundary Detected", (width - 250, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, red_color, 2)

    cv2.imshow("Original with ROI", frame)
    cv2.imshow("Grass Mask", grass_mask)
    cv2.imshow("White Mask", white_mask)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('p'):
        paused = not paused

cap.release()
cv2.destroyAllWindows()

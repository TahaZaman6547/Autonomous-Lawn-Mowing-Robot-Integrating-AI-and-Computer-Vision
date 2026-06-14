import cv2
import numpy as np
import requests
import time

cap = cv2.VideoCapture("640_2025-04-22_15-30-05.mp4")
paused = False
req = True

white_threshold = 25  # White detection threshold
MIN_AREA = 4000       # Object detection minimum area
t = 0.1
minV = 12

prev_state = ""
turned = False

def nothing(x):
    pass

# Create HSV trackbars for green (grass), white (boundary), and extra object
cv2.namedWindow("Trackbars", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Trackbars", 500, 600)

# Green - Grass
cv2.createTrackbar("LH", "Trackbars", 30, 179, nothing)
cv2.createTrackbar("LS", "Trackbars", 50, 255, nothing)#39
cv2.createTrackbar("LV", "Trackbars", 70, 255, nothing)
cv2.createTrackbar("UH", "Trackbars", 89, 179, nothing)
cv2.createTrackbar("US", "Trackbars", 255, 255, nothing)
cv2.createTrackbar("UV", "Trackbars", 255, 255, nothing)

# White - Boundary
cv2.createTrackbar("WLH", "Trackbars", 50, 179, nothing)
cv2.createTrackbar("WLS", "Trackbars", 0, 255, nothing)
cv2.createTrackbar("WLV", "Trackbars", 200, 255, nothing)
cv2.createTrackbar("WUH", "Trackbars", 179, 179, nothing)
cv2.createTrackbar("WUS", "Trackbars", 50, 255, nothing)
cv2.createTrackbar("WUV", "Trackbars", 255, 255, nothing)

# Object Detection - HSV range for special object
#bottle
'''cv2.createTrackbar("OH", "Trackbars", 85, 179, nothing)
cv2.createTrackbar("OS", "Trackbars", 100, 255, nothing)
cv2.createTrackbar("OV", "Trackbars", 150, 255, nothing)
cv2.createTrackbar("OUH", "Trackbars", 105, 179, nothing)
cv2.createTrackbar("OUS", "Trackbars", 255, 255, nothing)
cv2.createTrackbar("OUV", "Trackbars", 255, 255, nothing)'''
#can
cv2.createTrackbar("OH", "Trackbars", 91, 179, nothing)
cv2.createTrackbar("OS", "Trackbars", 179, 255, nothing)
cv2.createTrackbar("OV", "Trackbars", 24, 255, nothing)
cv2.createTrackbar("OUH", "Trackbars", 115, 179, nothing)
cv2.createTrackbar("OUS", "Trackbars", 255, 255, nothing)
cv2.createTrackbar("OUV", "Trackbars", 227, 255, nothing)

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

    hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)
    hsv2 = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    
    # Movement decision
    current_state = ""

    # Get values from trackbars
    lh, ls, lv = [cv2.getTrackbarPos(x, "Trackbars") for x in ("LH", "LS", "LV")]
    uh, us, uv = [cv2.getTrackbarPos(x, "Trackbars") for x in ("UH", "US", "UV")]
    wlh, wls, wlv = [cv2.getTrackbarPos(x, "Trackbars") for x in ("WLH", "WLS", "WLV")]
    wuh, wus, wuv = [cv2.getTrackbarPos(x, "Trackbars") for x in ("WUH", "WUS", "WUV")]
    oh, os, ov = [cv2.getTrackbarPos(x, "Trackbars") for x in ("OH", "OS", "OV")]
    ouh, ous, ouv = [cv2.getTrackbarPos(x, "Trackbars") for x in ("OUH", "OUS", "OUV")]

    # Create masks
    green_mask = cv2.inRange(hsv, np.array([lh, ls, lv]), np.array([uh, us, uv]))
    white_mask = cv2.inRange(hsv, np.array([wlh, wls, wlv]), np.array([wuh, wus, wuv]))
    object_mask = cv2.inRange(hsv2, np.array([oh, os, ov]), np.array([ouh, ous, ouv]))

    # ROI analysis
    mid = green_mask.shape[1] // 2
    roi_height = green_mask.shape[0]
    h_third = roi_height // 3

    left_grass = green_mask[h_third:, :mid]
    right_grass = green_mask[h_third:, mid:]
    left_white = white_mask[:h_third, :mid]
    right_white = white_mask[:h_third, mid:]

    # Calculate percentages
    left_grass_percent = (cv2.countNonZero(left_grass) / left_grass.size) * 100
    right_grass_percent = (cv2.countNonZero(right_grass) / right_grass.size) * 100
    left_white_percent = (cv2.countNonZero(left_white) / left_white.size) * 100
    right_white_percent = (cv2.countNonZero(right_white) / right_white.size) * 100

    if left_grass_percent > 30 and right_grass_percent > 30:
        current_state = "F"
    elif left_grass_percent < minV and right_grass_percent < minV:
        current_state = "S"
    elif 8 < left_grass_percent < 30 or 8 < right_grass_percent < 30:
        if left_grass_percent > right_grass_percent:
            current_state = "L"
        elif right_grass_percent > left_grass_percent:
            current_state = "R"

    # Object Detection via contours
    contours, _ = cv2.findContours(object_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area > MIN_AREA:
            x, y, w, h = cv2.boundingRect(cnt)
            #print(x)
            if x > 300:
                current_state = "L"
            else:
                current_state = "R"
            cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 255), 2)
            cv2.putText(frame, "Object", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 255), 2)


    # Boundary detection
    boundary_detected = False
    red = (0, 0, 255)
    if (left_white_percent > white_threshold or right_white_percent > white_threshold):
        if abs(left_white_percent - right_white_percent) > 5:
            boundary_detected = True
            current_state = "P"
            #turned = True

    # Send state once if changed
    if current_state and current_state != prev_state:
        try:
            print(f"Sent: {current_state}")
            if req:
                requests.get(f"http://192.168.4.1?State={current_state}", timeout=3.5)
                if current_state == "P":
                    time.sleep(3.5)
                else:
                    time.sleep(t)
            prev_state = current_state
        except requests.exceptions.RequestException as e:
            print("Request failed:", e)


    # Display overlays
    cv2.rectangle(frame, (roi_left, roi_top), (roi_right, roi_bottom), (0, 255, 0), 2)
    cv2.line(frame, (roi_left + mid, roi_top), (roi_left + mid, roi_bottom), (255, 255, 0), 2)
    cv2.line(frame, (roi_left, roi_top + h_third), (roi_right, roi_top + h_third), (255, 255, 255), 2)

    cv2.putText(frame, f"L-G: {left_grass_percent:.1f}%", (roi_left + 10, roi_top - 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
    cv2.putText(frame, f"R-G: {right_grass_percent:.1f}%", (roi_left + mid + 10, roi_top - 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
    cv2.putText(frame, f"L-W: {left_white_percent:.1f}%", (roi_left + 10, roi_top - 15),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, red if boundary_detected else (255, 255, 255), 2)
    cv2.putText(frame, f"R-W: {right_white_percent:.1f}%", (roi_left + mid + 10, roi_top - 15),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, red if boundary_detected else (255, 255, 255), 2)

    if boundary_detected:
        cv2.putText(frame, "Boundary Detected", (width - 250, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, red, 2)

    cv2.imshow("Main Frame", frame)
    cv2.imshow("Grass Mask", green_mask)
    cv2.imshow("White Mask", white_mask)
    cv2.imshow("Object Mask", object_mask)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('p'):
        paused = not paused

cap.release()
cv2.destroyAllWindows()

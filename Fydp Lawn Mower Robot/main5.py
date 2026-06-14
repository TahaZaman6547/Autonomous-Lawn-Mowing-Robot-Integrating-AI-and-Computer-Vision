import cv2
import numpy as np

def nothing(x):
    pass

def detect_obstacles(video_path):
    cap = cv2.VideoCapture(video_path)
    
    if not cap.isOpened():
        print("Error: Could not open video.")
        return
    
    # Create a window and trackbars
    cv2.namedWindow("Trackbars")
    cv2.createTrackbar("LH", "Trackbars", 20, 255, nothing)
    cv2.createTrackbar("LS", "Trackbars", 20, 255, nothing)
    cv2.createTrackbar("LV", "Trackbars", 40, 255, nothing)
    cv2.createTrackbar("UH", "Trackbars", 90, 255, nothing)
    cv2.createTrackbar("US", "Trackbars", 255, 255, nothing)
    cv2.createTrackbar("UV", "Trackbars", 255, 255, nothing)
    
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break  # Exit loop if no frame is captured
        
        # Get trackbar positions dynamically
        lh = cv2.getTrackbarPos("LH", "Trackbars")
        ls = cv2.getTrackbarPos("LS", "Trackbars")
        lv = cv2.getTrackbarPos("LV", "Trackbars")
        uh = cv2.getTrackbarPos("UH", "Trackbars")
        us = cv2.getTrackbarPos("US", "Trackbars")
        uv = cv2.getTrackbarPos("UV", "Trackbars")
        
        # Convert to HSV color space
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Define range for green color (grass)
        lower_green = np.array([lh, ls, lv])
        upper_green = np.array([uh, us, uv])
        
        # Create a mask for green areas
        mask = cv2.inRange(hsv, lower_green, upper_green)
        
        # Invert mask to get non-green regions (possible obstacles)
        mask_inv = cv2.bitwise_not(mask)
        
        # Find contours of obstacles
        contours, _ = cv2.findContours(mask_inv, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        # Draw bounding boxes around detected obstacles
        output = frame.copy()
        for contour in contours:
            if 4000 < cv2.contourArea(contour) < 10000:  # Ignore small noise
                x, y, w, h = cv2.boundingRect(contour)
                cv2.rectangle(output, (x, y), (x + w, y + h), (0, 0, 255), 2)
        
        # Show the result
        cv2.imshow('Obstacle Detection', output)
        cv2.imshow('Mask', mask_inv)
        
        # Press 'q' to exit the loop
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()

# Run the function with the given video file
detect_obstacles("data/reverse2.mp4")

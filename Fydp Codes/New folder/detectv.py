import cv2
import os

# Load Haar Cascade
cascade_path = "bottledetector.xml"
bottle_cascade = cv2.CascadeClassifier(cascade_path)

# Input video path
video_path = "640_2025-04-22_15-31-18.mp4"
cap = cv2.VideoCapture(video_path)

# Stats
frame_count = 0
detected = 0
undetected = 0
min_area = 6000  # Area threshold

# Create/open log files
detected_log_file = open("video_detected_frames.txt", "w")
undetected_log_file = open("video_undetected_frames.txt", "w")

while True:
    ret, frame = cap.read()
    if not ret:
        break  # End of video

    frame_count += 1
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    bottles = bottle_cascade.detectMultiScale(gray, scaleFactor=3, minNeighbors=2)

    valid_detection = False

    for (x, y, w, h) in bottles:
        area = w * h
        if area >= min_area:
            valid_detection = True
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            break  # Stop after first valid detection

    frame_name = f"Frame {frame_count}"

    if valid_detection:
        detected += 1
        log_message = f"{frame_name}: Bottle detected (valid)\n"
        detected_log_file.write(log_message)
    else:
        undetected += 1
        log_message = f"{frame_name}: No valid bottle detected\n"
        undetected_log_file.write(log_message)

    print(log_message.strip())

    # Show result
    cv2.imshow("Bottle Detection", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Cleanup
detected_log_file.close()
undetected_log_file.close()
cap.release()
cv2.destroyAllWindows()

# Summary
print("------ Video Detection Summary ------")
print(f"Total frames       : {frame_count}")
print(f"Frames detected    : {detected}")
print(f"Frames undetected  : {undetected}")

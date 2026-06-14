import cv2
import os

# Define the output directory
output_dir = "captured_images"  # Change this to the directory where you want to save the images
os.makedirs(output_dir, exist_ok=True)

# Initialize the webcam
cap = cv2.VideoCapture(1)

# Check if the webcam is opened correctly
if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()

# Counter for saved images
img_counter = 202

while True:
    # Capture frame-by-frame
    ret, frame = cap.read()

    # If frame is read correctly ret is True
    if not ret:
        print("Error: Failed to capture image.")
        break

    # Resize the frame to 240x240 pixels
    frame_resized = cv2.resize(frame, (320, 240))

    # Display the resulting frame
    cv2.imshow('Webcam - Press "s" to Save Image', frame_resized)

    # Wait for a key press
    key = cv2.waitKey(1)

    if key % 256 == ord('s'):
        # 's' key pressed - save the image
        img_name = f"image_{img_counter}.png"  # You can change the format to .jpg or others if needed
        cv2.imwrite(os.path.join(output_dir, img_name), frame_resized)
        print(f"{img_name} saved!")
        img_counter += 1

    elif key % 256 == ord('q'):
        # 'q' key pressed - exit the loop
        print("Exiting...")
        break

# When everything is done, release the capture and close the windows
cap.release()
cv2.destroyAllWindows()

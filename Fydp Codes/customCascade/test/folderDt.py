import cv2
import os

# Path to the folder containing images
input_folder = 'rawdata'

# Load your custom Haar Cascade
cascade_path = 'potdetector.xml'  # Update with your custom cascade path
custom_cascade = cv2.CascadeClassifier(cascade_path)

# Check if the cascade has loaded correctly
if custom_cascade.empty():
    raise IOError("Failed to load custom Haar Cascade.")

# Loop through all image files in the folder
for filename in os.listdir(input_folder):
    if filename.endswith(('.png', '.jpg', '.jpeg', '.bmp')):  # Supported image formats
        image_path = os.path.join(input_folder, filename)
        
        # Load the image
        image = cv2.imread(image_path)
        if image is None:
            print(f"Failed to load image: {filename}")
            continue
        
        # Convert the image to grayscale
        gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Adjust detection sensitivity parameters
        scale_factor = 4.05  # Lower value for higher sensitivity
        min_neighbors = 4    # Lower value for higher sensitivity

        # Detect objects using the custom cascade
        objects = custom_cascade.detectMultiScale(gray_image, scaleFactor=scale_factor, minNeighbors=min_neighbors)

        
        # Draw rectangles around detected objects
        for (x, y, w, h) in objects:
            cv2.rectangle(image, (x, y), (x + w, y + h), (255, 0, 0), 2)
        
        # Display the output for each image
        cv2.imshow(f'Detected Objects - {filename}', image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

print("Detection completed for all images.")

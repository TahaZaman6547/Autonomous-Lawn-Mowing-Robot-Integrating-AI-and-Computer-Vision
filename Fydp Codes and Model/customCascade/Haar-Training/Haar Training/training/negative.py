import cv2
import os

# Path to the folder containing images
input_folder = 'negative'
output_folder = 'neg'

# Create the output folder if it doesn't exist
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Loop through all files in the folder
for filename in os.listdir(input_folder):
    if filename.endswith(('.png', '.jpg', '.jpeg', '.bmp')):  # Supported image formats
        # Construct full file path
        img_path = os.path.join(input_folder, filename)
        
        # Read the image
        image = cv2.imread(img_path)
        
        # Convert the image to grayscale
        gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Save the grayscale image to the output folder
        output_path = os.path.join(output_folder, filename)
        cv2.imwrite(output_path, gray_image)

print("Conversion to grayscale completed!")

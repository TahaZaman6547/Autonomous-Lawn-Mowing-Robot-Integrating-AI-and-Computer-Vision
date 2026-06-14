import os
from PIL import Image

# Specify the directory containing JPG files
input_directory = 'rawData'  # Update with your directory path
output_directory = 'rd'  # Update with your output directory path

# Create output directory if it doesn't exist
if not os.path.exists(output_directory):
    os.makedirs(output_directory)

# Loop through all files in the input directory
for filename in os.listdir(input_directory):
    if filename.lower().endswith('.png'):
        # Construct the full file path
        jpg_file_path = os.path.join(input_directory, filename)
        
        # Open the JPG file
        with Image.open(jpg_file_path) as img:
            # Convert the JPG to BMP
            bmp_filename = filename[:-4] + '.bmp'  # Replace .jpg with .bmp
            bmp_file_path = os.path.join(output_directory, bmp_filename)
            img.save(bmp_file_path, 'BMP')  # Save as BMP

        print(f'Converted {filename} to {bmp_filename}')

print('All JPG files have been converted to BMP.')

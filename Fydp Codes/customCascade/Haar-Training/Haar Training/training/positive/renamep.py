import os

# Path to the folder containing files
folder_path = 'rawdata'

# Get a list of files in the folder
files = os.listdir(folder_path)

# Sort the files to ensure consistent ordering (optional)
files.sort()

# Loop through the files and rename them
for index, filename in enumerate(files):
    # Construct the new file name
    new_name = f"a{index + 1}{os.path.splitext(filename)[1]}"  # Preserve the original file extension
    
    # Get the full path for the current file and the new file name
    old_file = os.path.join(folder_path, filename)
    new_file = os.path.join(folder_path, new_name)
    
    # Rename the file
    os.rename(old_file, new_file)

print("Files renamed successfully!")

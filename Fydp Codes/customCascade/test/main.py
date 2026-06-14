import cv2

# Load your custom Haar Cascade
cascade_path = 'plantdetector.xml'  # Update with your custom cascade path
custom_cascade = cv2.CascadeClassifier(cascade_path)

# Check if the cascade has loaded correctly
if custom_cascade.empty():
    raise IOError("Failed to load custom Haar Cascade.")

# Load an image from file
image_path = '11.jpg'  # Update with your image path
image = cv2.imread(image_path)

if image is None:
    raise IOError("Failed to load image.")

# Convert the image to grayscale
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Detect objects using the custom cascade
objects = custom_cascade.detectMultiScale(gray_image, scaleFactor=1.1, minNeighbors=5)

# Draw rectangles around detected objects
for (x, y, w, h) in objects:
    cv2.rectangle(image, (x, y), (x + w, y + h), (255, 0, 0), 2)

# Display the output
cv2.imshow('Detected Objects', image)
cv2.waitKey(0)
cv2.destroyAllWindows()

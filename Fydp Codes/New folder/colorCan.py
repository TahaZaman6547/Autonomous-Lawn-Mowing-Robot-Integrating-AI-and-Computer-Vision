import cv2
import numpy as np

def nothing(x):
    pass

# Load the image
image = cv2.imread("can.png")
if image is None:
    print("Error: image.png not found.")
    exit()

# Resize for display purposes (optional)
image = cv2.resize(image, (640, 480))

# Create a window and trackbars
cv2.namedWindow("Trackbars")
cv2.resizeWindow("Trackbars", 400, 300)

cv2.createTrackbar("Hue Min", "Trackbars", 99, 179, nothing)
cv2.createTrackbar("Hue Max", "Trackbars", 138, 179, nothing)
cv2.createTrackbar("Sat Min", "Trackbars", 147, 255, nothing)
cv2.createTrackbar("Sat Max", "Trackbars", 255, 255, nothing)
cv2.createTrackbar("Val Min", "Trackbars", 70, 255, nothing)
cv2.createTrackbar("Val Max", "Trackbars", 255, 255, nothing)

while True:
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    h_min = cv2.getTrackbarPos("Hue Min", "Trackbars")
    h_max = cv2.getTrackbarPos("Hue Max", "Trackbars")
    s_min = cv2.getTrackbarPos("Sat Min", "Trackbars")
    s_max = cv2.getTrackbarPos("Sat Max", "Trackbars")
    v_min = cv2.getTrackbarPos("Val Min", "Trackbars")
    v_max = cv2.getTrackbarPos("Val Max", "Trackbars")

    lower = np.array([h_min, s_min, v_min])
    upper = np.array([h_max, s_max, v_max])

    mask = cv2.inRange(hsv, lower, upper)
    result = cv2.bitwise_and(image, image, mask=mask)

    # Show images
    cv2.imshow("Original", image)
    cv2.imshow("Mask", mask)
    cv2.imshow("Filtered Result", result)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()

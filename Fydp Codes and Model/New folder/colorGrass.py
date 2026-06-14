import cv2
import numpy as np

def nothing(x):
    pass

# Load the image
image = cv2.imread("ggh1.png")
if image is None:
    print("Error: image.png not found.")
    exit()

# Resize for display purposes (optional)
image = cv2.resize(image, (640, 480))

# Create a window and trackbars
cv2.namedWindow("Trackbars")
cv2.resizeWindow("Trackbars", 400, 300)

'''cv2.createTrackbar("Hue Min", "Trackbars", 32, 179, nothing)
cv2.createTrackbar("Hue Max", "Trackbars", 52, 179, nothing)
cv2.createTrackbar("Sat Min", "Trackbars", 26, 255, nothing)
cv2.createTrackbar("Sat Max", "Trackbars", 65, 255, nothing)
cv2.createTrackbar("Val Min", "Trackbars", 63, 255, nothing)
cv2.createTrackbar("Val Max", "Trackbars", 255, 255, nothing)'''

#green
'''cv2.createTrackbar("Hue Min", "Trackbars", 40, 179, nothing)
cv2.createTrackbar("Hue Max", "Trackbars", 91, 179, nothing)
cv2.createTrackbar("Sat Min", "Trackbars", 44, 255, nothing)
cv2.createTrackbar("Sat Max", "Trackbars", 123, 255, nothing)
cv2.createTrackbar("Val Min", "Trackbars", 98, 255, nothing)
cv2.createTrackbar("Val Max", "Trackbars", 230, 255, nothing)'''

#white
'''cv2.createTrackbar("Hue Min", "Trackbars", 77, 179, nothing)
cv2.createTrackbar("Hue Max", "Trackbars", 116, 179, nothing)
cv2.createTrackbar("Sat Min", "Trackbars", 0, 255, nothing)
cv2.createTrackbar("Sat Max", "Trackbars", 79, 255, nothing)
cv2.createTrackbar("Val Min", "Trackbars", 191, 255, nothing)
cv2.createTrackbar("Val Max", "Trackbars", 255, 255, nothing)'''

#extremeWhite
'''cv2.createTrackbar("Hue Min", "Trackbars", 88, 179, nothing)
cv2.createTrackbar("Hue Max", "Trackbars", 179, 179, nothing)
cv2.createTrackbar("Sat Min", "Trackbars", 0, 255, nothing)
cv2.createTrackbar("Sat Max", "Trackbars", 42, 255, nothing)
cv2.createTrackbar("Val Min", "Trackbars", 246, 255, nothing)
cv2.createTrackbar("Val Max", "Trackbars", 255, 255, nothing)'''

#maincode
cv2.createTrackbar("Hue Min", "Trackbars", 55, 179, nothing)
cv2.createTrackbar("Hue Max", "Trackbars", 0, 179, nothing)
cv2.createTrackbar("Sat Min", "Trackbars", 200, 255, nothing)
cv2.createTrackbar("Sat Max", "Trackbars", 179, 255, nothing)
cv2.createTrackbar("Val Min", "Trackbars", 30, 255, nothing)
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

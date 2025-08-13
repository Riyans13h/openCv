import cv2

# Read the image
image = cv2.imread("/home/riyansh/Ariyansh/OpenCv/imageProccesing/counterAndshape/image.png")  # this is color (BGR)

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Convert to binary using threshold
_, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

# Find contours on binary image
contours, hierarchy = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

# Draw contours
cv2.drawContours(image, contours, -1, (0, 255, 0), 2)

# Save result
cv2.imwrite("contours.png", image)

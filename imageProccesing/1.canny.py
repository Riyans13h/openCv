import cv2

# Read the image in grayscale
image = cv2.imread("/home/riyansh/Ariyansh/OpenCv/imageProccesing/image.png", cv2.IMREAD_GRAYSCALE)

# Apply Canny edge detection
edges = cv2.Canny(image, 50, 150)

# Save the result with an extension
cv2.imwrite("canny.png", edges)

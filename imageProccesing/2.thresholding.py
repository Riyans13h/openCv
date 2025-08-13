import cv2

# Read the image in grayscale
image = cv2.imread("/home/riyansh/Ariyansh/OpenCv/imageProccesing/image.png", cv2.IMREAD_GRAYSCALE)

# Apply Canny edge detection
ret , thresh_img = cv2.threshold( image ,120 ,  250 ,  cv2.THRESH_BINARY )

# Save the result with an extension
cv2.imwrite("threshold.png", thresh_img)

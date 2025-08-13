import cv2

# Read the image
image = cv2.imread("harsh.jpg")

if image is not None:
    # Display the image
    cv2.imshow("Image Showing", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Image not loaded successfully")
success =cv2.imwrite("output.jpg" , image) 
print( success)

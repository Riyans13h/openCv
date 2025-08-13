import cv2

image = cv2.imread("/home/riyansh/Ariyansh/OpenCv/harsh.jpg")
if image is None:
    print ( " image not found")
else:
    resized=cv2.resize(image , ( 200, 200))

#cv2.imshow("image" resized)



cv2.imwrite("output.jpg" ,resized)
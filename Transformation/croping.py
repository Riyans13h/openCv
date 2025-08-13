import cv2

image =  cv2.imread("/home/riyansh/Ariyansh/OpenCv/harsh.jpg")

croped = image[100:200 , 50:100]
cv2.imwrite("cropedOpt.jpg" , croped)

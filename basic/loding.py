import cv2

image = cv2.imread("harsh.jpg")

if image is None:
    print ("Error:image Not found")
else :
    print( " image load succfully")
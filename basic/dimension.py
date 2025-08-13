import cv2

image= cv2.imread("harsh.jpg" )
h , w, c =image.shape
print (h, w, c )
#   bgr to gray
gray=cv2.cvtColor( image , cv2.COLOR_BGR2GRAY)
cv2.imshow(" gray image" , gray)
cv2.waitKey(0)
cv2.destroyAllWindow()
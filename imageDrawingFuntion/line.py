import cv2

image =cv2.imread("/home/riyansh/Ariyansh/OpenCv/harsh.jpg")
pt1= (3 , 10 )
pt2=( 200, 10)
color = ( 255 ,  0 , 0)
lineImage=cv2.line( image , pt1, pt2 , color , 100)

cv2.imwrite("lineImage.jpg" , image  )
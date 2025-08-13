import cv2
import numpy as np

# Create two blank black images
img1 = np.zeros((300, 300), dtype="uint8")
img2 = np.zeros((300, 300), dtype="uint8")

# Draw shapes on them
cv2.circle(img1, (150, 150), 100, 255, -1)
#cv2.line(img1, (100, 100), (250, 250), 255, -1)

cv2.rectangle(img2, (100, 100), (250, 250), 255, -1)

# Bitwise operations
band = cv2.bitwise_and(img1, img2)
bor = cv2.bitwise_or(img1, img2)
bnot = cv2.bitwise_not(img1)

# Save results
cv2.imwrite("and.png", band)
cv2.imwrite("or.png", bor)
cv2.imwrite("not.png", bnot)

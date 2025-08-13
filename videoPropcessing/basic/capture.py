import cv2

# Correct spelling: VideoCapture
cap = cv2.VideoCapture(0)

while True:
    # cap.read() returns two values: ret (True/False) and frame
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame")
        break

    cv2.imshow("Webcam Feed", frame)

    # Correct spelling: waitKey (capital K)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        print("Quitting...")
        break

cap.release()
cv2.destroyAllWindows()

import cv2

# Open the camera
camera = cv2.VideoCapture(0)

# Get frame width and height
frameW = int(camera.get(cv2.CAP_PROP_FRAME_WIDTH))
frameH = int(camera.get(cv2.CAP_PROP_FRAME_HEIGHT))  # Fixed: was wrong property

# Define codec and create VideoWriter object
codec = cv2.VideoWriter_fourcc(*"XVID")
recorder = cv2.VideoWriter("My_video.avi", codec, 20, (frameW, frameH))

while True:
    success, frame = camera.read()
    if not success:  # success is a boolean, not a function
        break

    recorder.write(frame)  # Fixed: was "image"
    cv2.imshow('Recording Live', frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):  # Fixed: ord instead of qud
        break

# Release resources
camera.release()
recorder.release()
cv2.destroyAllWindows()

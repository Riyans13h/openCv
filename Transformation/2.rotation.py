import cv2

# Read image
image = cv2.imread("/home/riyansh/Ariyansh/OpenCv/harsh.jpg")

if image is None:
    print("❌ Error: Image not found or path incorrect")
else:
    # Get height, width, channels
    h, w, c = image.shape

    # Calculate center of image
    center = (w // 2, h // 2)

    # Create rotation matrix (90 degrees clockwise)
    m = cv2.getRotationMatrix2D(center, 90, 1.0)

    # Perform rotation
    rotated = cv2.warpAffine(image, m, (w, h))

    # Save rotated image
    cv2.imwrite("rotated.jpg", rotated)
    print("✅ Rotated image saved as 'rotated.jpg'")
import cv2

# Read image
image = cv2.imread("/home/riyansh/Ariyansh/OpenCv/harsh.jpg")

if image is None:
    print("❌ Error: Image not found or path incorrect")
else:
    # Get height, width, channels
    h, w, c = image.shape

    # Calculate center of image
    center = (w // 2, h // 2)

    # Create rotation matrix (90 degrees clockwise)
    m = cv2.getRotationMatrix2D(center, 90, 1.0)

    # Perform rotation
    rotated = cv2.warpAffine(image, m, (w, h))

    # Save rotated image
    cv2.imwrite("rotated.jpg", rotated)
    print("✅ Rotated image saved as 'rotated.jpg'")

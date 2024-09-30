import cv2


def getCameraFeed():
    # Open the default webcam (0)
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: Could not open video stream from webcam")
    else:
        while True:
            # Capture frame-by-frame
            ret, frame = cap.read() # ret is a boolean that returns true if the frame is available, frame is the image

            if not ret:
                print("Failed to grab frame")
                break

            # Yield the frame to the calling function/component
            yield frame

    # Release the capture when done
    cap.release()
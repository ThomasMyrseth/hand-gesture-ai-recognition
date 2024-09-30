import cv2

from adjustVolume import (
    set_volume,
    decrease_volume,
    increase_volume,
    get_current_volume,
)
from getCameraFeed import getCameraFeed
from predictImage import predict_image


import time


def proccesCamera():
    counter = 0

    for frame in getCameraFeed():
        counter += 1
        if counter % 5 != 0:  # Skip 4 out of 5 frames
            print("skip frame")
            # Show the frame without processing
            cv2.imshow("Camera feed", frame)

            # stop if Q is pressed
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
            continue

        # Process every 5th frame
        results = predict_image(frame)

        # Find the best detection with the highest confidence
        best_box = None
        highest_conf = 0
        imageClass = None
        for result in results:
            for box in result.boxes:
                if box.conf.item() > highest_conf:
                    highest_conf = box.conf.item()
                    best_box = box
                    imageClass = int(box.cls.item())

        # if there is a box, draw it on the frame
        if best_box is not None:
            box_coords = best_box.xyxy[0].tolist()  # Extract box coordinates
            x_min, y_min, x_max, y_max = [int(c) for c in box_coords]
            confidence = best_box.conf.item()

            # Draw the box
            cv2.rectangle(frame, (x_min, y_min), (x_max, y_max), (0, 255, 0), 2)
            imageClassNames = [
                "Down",
                "Left",
                "Right",
                "Stop",
                "Thumbs Down",
                "Thumbs up",
                "Up",
            ]
            label = f"Conf: {confidence:.2f}, class: {imageClassNames[imageClass]}, {imageClass}"
            cv2.putText(
                frame,
                label,
                (x_min, y_min - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (0, 255, 0),
                2,
            )

        # Show the result in the same window
        cv2.imshow("Predictions", frame)

        if imageClass is None:
            None  # do nothing
        elif imageClass in [0, 1, 4]:  # hand points down, left or thumbs down
            print(f"imageClass: {imageClassNames[imageClass]}")
            print("decreasing volume")
            decrease_volume(10)  # decrease 10% per frame
        elif imageClass in [2, 5, 6]:  # hand points right, up or thumbs up
            print(f"imageClass: {imageClassNames[imageClass]}")
            print("increasing volume")
            increase_volume(10)  # increase by 10% on every frame

    # closing all windows from cameraFeed
    cv2.destroyAllWindows()


    
proccesCamera()

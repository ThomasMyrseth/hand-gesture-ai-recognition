from ultralytics import YOLO
import cv2
import os


def predict_image(image_path):
    # Load the trained YOLOv8 model
    model = YOLO("runs/train/v1/best.pt")

    # Predict the class and bounding box of the tumour in the image
    results = model(image_path)
    return results


# Function to draw bounding boxes
def drawBoundingBox(image_path, boxes, output_path):
    # Read the image using OpenCV
    img = cv2.imread(image_path)

    # Loop over each detection
    for box in boxes:
        boxCordinates = box.xyxy[0]  # Extract the bounding box coordinates
        x_min = int(boxCordinates[0].item())
        y_min = int(boxCordinates[1].item())
        x_max = int(boxCordinates[2].item())
        y_max = int(boxCordinates[3].item())

        # Draw the rectangle (bounding box) on the image
        cv2.rectangle(
            img, (x_min, y_min), (x_max, y_max), (0, 255, 0), 2
        )  # Green box, 2 px thickness

        conf = box.conf.item() # Confidence score
        label = f"Conf: {conf:.2f}"
        cv2.putText(
            img, label, (x_min, y_min - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2
        )

    # Save the image with bounding boxes
    cv2.imwrite(output_path, img)


def predictAndFormat(image_path, output_path, drawBox):
    # Predict the class and bounding box of the tumour in the image
    results = predict_image(image_path) #there may be multiple images in the results

    # Draw bounding boxes on the image
    if drawBox:
        for result in results:
            drawBoundingBox(image_path, result.boxes, output_path)

    return results


def getNumberOfFingers(image_path):
    results = predict_image(image_path)
    return len(results[0].boxes)


ouputPath = "/Users/thomasmyrseth1/Desktop/handVolumeReader/runs/train/v1/test/test1.jpg"
inputPath = "datasets/handGestureLabeled/test/images/test1.jpg"

predictAndFormat(inputPath, ouputPath, True)

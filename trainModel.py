from ultralytics import YOLO
import torch
import os



def trainModel():
    if torch.cuda.is_available():
        print("\n\n\nCUDA is available!\n\n\n")
        device = "cuda"
    else:
        print("\n\n\nCUDA is not available.\n\n\n")
        device = "cpu"  # Fallback to CPU if no GPU available

    model = YOLO("yolov8s.pt")  # Load pre-trained YOLOv8s model

    # Train
    model.train(
        data='/home/paperspace/handVolumeReader/datasets/handGestureLabeled/data.yaml',
        epochs=200,
        batch=32,
        imgsz=640,  # Resize image to 640x640px
        device=device,  # Use CUDA if available
        project="runs/train",
        name="v1",
        exist_ok=True,  # Not raise an error if the run directory already exists
        workers=4,
        profile=True,  # Profile the training process
    )


# Call the trainModel function
trainModel()




# Add this at the end of your script after training finishes
os.system('sudo shutdown now')
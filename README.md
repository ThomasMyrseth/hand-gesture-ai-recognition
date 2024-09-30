Hand Gesture AI Recognition

This project is a hand gesture recognition system using a YOLOv8 model trained to detect various hand gestures such as thumbs up, thumbs down, stop, and directional gestures. The gestures are used to control system volume, increasing or decreasing based on the gesture detected.

Features

	•	Real-time detection of hand gestures using a webcam.
	•	Adjusts system volume based on recognized gestures.
	•	Skips frames to improve performance.
	•	Utilizes OpenCV for video capture and YOLOv8 for gesture detection.

Usage

To start the real-time gesture recognition and control system volume based on detected gestures:

	1.	Run the main.py file:
        python main.py

How It Works

	•	The program uses your webcam feed to capture video frames.
	•	YOLOv8 detects the hand gestures and classifies them into one of the predefined categories.
	•	Depending on the detected gesture:
	•	Thumbs Up / Up / Right: Volume increases.
	•	Thumbs Down / Down / Left: Volume decreases.
	•	Stop gesture: Volume adjustment pauses.

Contribution

Feel free to fork this repository and open pull requests for improvements.
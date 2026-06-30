
import cv2
from ultralytics import YOLO
import os
import time

def get_pi_traffic_counts(model_path='train_results/weights/best.pt'):
    """
    Captures a frame from the Pi camera and returns (car_count, bus_count).
    """
    if not os.path.exists(model_path):
        return "Error: Model file not found.", 0, 0
    
    # Load the model
    model = YOLO(model_path)

    # Initialize the camera (0 is usually the Pi Camera/USB cam)
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        return "Error: Could not open camera.", 0, 0

    # Warm up
    time.sleep(1)

    # Capture frame
    ret, frame = cap.read()
    cap.release()

    if not ret:
        return "Error: Could not read frame.", 0, 0

    # Perform detection
    results = model(frame, verbose=False)

    car_count = 0
    bus_count = 0

    for result in results:
        car_count = (result.boxes.cls == 0).sum().item()
        bus_count = (result.boxes.cls == 1).sum().item()

    return int(car_count), int(bus_count)

if __name__ == '__main__':
    # Local test on the Pi
    cars, buses = get_pi_traffic_counts()
    print(f'Detected {cars} cars and {buses} buses.')

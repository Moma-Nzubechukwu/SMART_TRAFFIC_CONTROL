import cv2
import numpy as np
from ultralytics import YOLO
import os
import subprocess

def get_pi_traffic_counts(model_path='train_results/weights/best.pt'):
    """
    Captures a frame using native rpicam tools and returns (car_count, bus_count).
    """
    # 1. Validate Model Existence
    if not os.path.exists(model_path):
        print(f"Error: Model file not found at {model_path}.")
        return 0, 0
    
    # Load the YOLO model
    model = YOLO(model_path)

    # 2. Capture Frame Natively via libcamera-apps CLI directly to an in-memory buffer
    # This completely avoids OpenCV VideoCapture array allocation bugs on the Pi
    cmd = ["rpicam-still", "-e", "jpg", "-n", "-t", "1000", "-o", "-"]
    
    try:
        # Run process and extract the binary stream output
        process = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
        image_bytes = process.stdout
    except subprocess.CalledProcessError as e:
        print("Error: Native libcamera capture failed.")
        print(e.stderr.decode())
        return 0, 0

    # 3. Decode the byte array directly into an OpenCV-ready NumPy array image
    nparr = np.frombuffer(image_bytes, np.uint8)
    frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    if frame is None:
        print("Error: Could not decode captured bytes into an image array.")
        return 0, 0

    # 4. Perform Vision AI Detection
    results = model(frame, verbose=False)

    car_count = 0
    bus_count = 0

    # Extract target class instances from tensor results
    for result in results:
        car_count = (result.boxes.cls == 0).sum().item()
        bus_count = (result.boxes.cls == 1).sum().item()

    return int(car_count), int(bus_count)

if __name__ == '__main__':
    print("Initializing system and loading model components...")
    cars, buses = get_pi_traffic_counts()
    print(f"\n--- Inference Result ---")
    print(f"Detected {cars} cars and {buses} buses.")


import cv2
from ultralytics import YOLO
import os

# Path to weights relative to the folder structure
model_path = 'train_results/weights/best.pt'

if not os.path.exists(model_path):
    print(f"Error: Weights not found at {model_path}")
    print("Make sure you are running this script from the root of the downloaded backup folder.")
    exit()

# Load the trained YOLO model
model = YOLO(model_path)

# Open the default laptop camera
cap = cv2.VideoCapture(0)

print("Starting live detection... Press 'q' to quit.")

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("Failed to grab frame.")
        break

    # Run YOLOv8 inference on the frame
    # stream=True is more memory efficient for video
    results = model(frame, stream=True)

    for r in results:
        # 1. Encircle objects: result.plot() renders the bounding boxes and labels
        annotated_frame = r.plot() 

        # 2. Count detected objects
        # Class 0 = car, Class 1 = bus (based on your training config)
        car_count = (r.boxes.cls == 0).sum().item()
        bus_count = (r.boxes.cls == 1).sum().item()

        # 3. Add an overlay counter on the screen
        text = f'Live Count - Cars: {int(car_count)} | Buses: {int(bus_count)}'
        cv2.putText(annotated_frame, text, (20, 50), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 0), 2, cv2.LINE_AA)

        # Display the resulting frame
        cv2.imshow("Traffic Detection (Cars & Buses)", annotated_frame)

    # Press 'q' on the keyboard to exit the loop
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
print("Detection stopped.")

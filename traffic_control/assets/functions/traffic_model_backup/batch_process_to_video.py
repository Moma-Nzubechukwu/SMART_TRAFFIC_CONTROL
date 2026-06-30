
import cv2
import os
from ultralytics import YOLO

# --- CONFIGURATION ---
input_folder = 'path/to/your/images'  # Change this to your local images folder
output_folder = 'processed_results'    # Folder where the video will be saved
model_path = 'train_results/weights/best.pt'
video_name = 'detected_traffic.mp4'
# ---------------------

if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Load Model
model = YOLO(model_path)

# Get list of images
images = [img for img in os.listdir(input_folder) if img.lower().endswith(('.png', '.jpg', '.jpeg'))]
images.sort() # Ensure they are in order

if not images:
    print("No images found in the input folder!")
    exit()

# Initialize video writer using the first image for dimensions
first_image = cv2.imread(os.path.join(input_folder, images[0]))
height, width, layers = first_image.shape
fourcc = cv2.VideoWriter_fourcc(*'mp4v') 
video = cv2.VideoWriter(os.path.join(output_folder, video_name), fourcc, 5, (width, height))

print(f"Processing {len(images)} images...")

for i, image_name in enumerate(images):
    img_path = os.path.join(input_folder, image_name)
    frame = cv2.imread(img_path)
    
    # Detect
    results = model(frame)
    
    for r in results:
        # Annotate (Draw circles/boxes)
        annotated_frame = r.plot()
        
        # Count
        car_count = (r.boxes.cls == 0).sum().item()
        bus_count = (r.boxes.cls == 1).sum().item()
        
        # Overlay count text
        text = f'Cars: {int(car_count)} | Buses: {int(bus_count)}'
        cv2.putText(annotated_frame, text, (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        # Write frame to video
        video.write(annotated_frame)
    
    if i % 10 == 0:
        print(f"Processed {i}/{len(images)} images...")

video.release()
print(f"Done! Video saved to {os.path.join(output_folder, video_name)}")

from flask import Flask, request, jsonify, send_from_directory
from ultralytics import YOLO
import os
import tempfile
import cv2
import time

app = Flask(__name__)

# =========================
# OUTPUT FOLDER
# =========================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)

print("📁 OUTPUT DIRECTORY:", OUTPUT_DIR)

# =========================
# MODEL
# =========================

model = YOLO("train_results/weights/best.pt")



TRACK_CLASSES = {"car", "bus"}

# 🔥 confidence threshold (GLOBAL RULE)
CONF_THRESHOLD = 0.30


# =========================
# ROUTE
# =========================

@app.route("/", methods=["GET"])
def index():
    return "mct491group2server", 200

@app.route("/track", methods=["POST"])
def track():

    if "image" not in request.files:
        return jsonify({"error": "No image uploaded"}), 400

    file = request.files["image"]

    with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as temp:
        file.save(temp.name)
        frame_path = temp.name

    # Track objects
    results = model.track(
        source=frame_path,
        persist=True,
        tracker="bytetrack.yaml",
        conf=CONF_THRESHOLD,
        verbose=False
    )

    os.remove(frame_path)

    cars = []
    buses = []

    for r in results:

        if r.boxes is None:
            continue

        ids = r.boxes.id

        for i, box in enumerate(r.boxes):

            conf = float(box.conf[0])

            if conf < CONF_THRESHOLD:
                continue

            cls = int(box.cls[0])
            name = model.names[cls].lower()

            if name not in TRACK_CLASSES:
                continue

            track_id = None

            if ids is not None:
                track_id = int(ids[i])

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            obj = {
                "id": track_id,
                "confidence": conf,
                "bbox": [x1, y1, x2, y2]
            }

            if name == "car":
                cars.append(obj)

            elif name == "bus":
                buses.append(obj)

    return jsonify({
        "car_present": len(cars) > 0,
        "bus_present": len(buses) > 0,
        "cars": cars,
        "buses": buses,
        "total": len(cars) + len(buses)
    })

@app.route("/predict", methods=["POST"])
def predict():

    if "image" not in request.files:
        return jsonify({"error": "no image uploaded"}), 400

    file = request.files["image"]

    with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as temp:
        file.save(temp.name)
        input_path = temp.name

    results = model(input_path)

    cars = 0
    buses = 0
    annotated_frame = None

    for r in results:

        # draw boxes
        annotated_frame = r.plot()

        # count only strong detections
        for box in r.boxes:

            conf = float(box.conf[0])

            # 🚫 ignore weak detections
            if conf < CONF_THRESHOLD:
                continue

            cls = int(box.cls[0])
            name = model.names[cls].lower()

            if name == "car":
                cars += 1
            elif name == "bus":
                buses += 1

    # =========================
    # SAVE IMAGE
    # =========================

    timestamp = int(time.time() * 1000)
    output_name = f"annotated_{timestamp}.jpg"
    output_path = os.path.join(OUTPUT_DIR, output_name)

    success = cv2.imwrite(output_path, annotated_frame)

    print("💾 Saved:", output_path, "Success:", success)

    os.remove(input_path)

    return jsonify({
        "success": True,
        "confidence_threshold": CONF_THRESHOLD,
        "cars": cars,
        "buses": buses,
        "total": cars + buses,
        "image": output_name,
        "url": f"http://127.0.0.1:5000/outputs/{output_name}"
    })


# =========================
# SERVE OUTPUTS
# =========================

@app.route("/outputs/<filename>")
def get_image(filename):
    return send_from_directory(OUTPUT_DIR, filename)


# =========================
# RUN
# =========================

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False,
        use_reloader=False
    )

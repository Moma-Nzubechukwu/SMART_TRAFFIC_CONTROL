import requests
import cv2

def capture_and_detect(picam2, server_url):

    frame = picam2.capture_array()

    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

    success, encoded = cv2.imencode(
        ".jpg",
        frame,
        [cv2.IMWRITE_JPEG_QUALITY, 80]
    )

    if not success:
        return None

    response = requests.post(
        server_url,
        files={
            "image": (
                "frame.jpg",
                encoded.tobytes(),
                "image/jpeg"
            )
        }
    )

    response.raise_for_status()

    return response.json()

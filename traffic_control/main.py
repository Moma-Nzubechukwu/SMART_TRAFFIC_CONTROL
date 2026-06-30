from gpiozero import LED #type:ignore
from assets.Objects.traffic_state import Manage_lane
from assets.Objects.servo import Servosg90

from assets.functions.camera import picam2
from assets.functions.take_photo import capture_and_detect
from assets.functions.track import track
from assets.functions.scan_ips import discover_server
from assets.functions.generate_no_of_cars import get_number_of_cars
from assets.functions.leds.turn_led import manage_light

import time
from pprint import pprint


ip = discover_server()

PREDICT_URL = f"http://{ip}:5000/predict"
TRACK_URL = f"http://{ip}:5000/track"


led_pins = {
    "lane1": {
        "red": 2,
        "green": 3,
        "yellow": 4,
        "servo_value":160
    },
    "lane2": {
        "red": 17,
        "green": 27,
        "yellow": 22,
        "servo_value":40
    },
    "lane3": {
        "red": 25,
        "green": 8,
        "yellow": 7,
        "servo_value":10
    }
}


def main():

    servo = Servosg90(18)

    laneObj = Manage_lane(led_pins)

    while True:
        lane_no =  get_number_of_cars(3, servo, picam2, PREDICT_URL)
        laneObj.update_lane_no(lane_no)




        laneObj.traffic_control(laneObj, track, picam2,TRACK_URL, servo)
        laneObj.rearange_tolargest_first()

        time.sleep(1)


if __name__ == "__main__":
    main()

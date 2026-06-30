import random
from assets.Objects.servo import Servosg90
from assets.functions.take_photo import capture_and_detect
import time
def get_number_of_cars(no_of_lane:int, servo:Servosg90,  picam2, PREDICT_URL)-> list[int|None]:
    lane_list:list[int|None] = []
    servo.move_servo_to_start_position()
    for i in range(no_of_lane):
        print("turning servo")
        servo.change_position_acordingly()
        result:dict[str,int|str|float] = capture_and_detect(picam2,PREDICT_URL)
        lane_list.append(result["cars"] + (result["buses"]))
        time.sleep(1)

    return lane_list

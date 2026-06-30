import os
from gpiozero import Servo #type: ignore 
os.environ['GPIOZERO_PIN_FACTORY'] = 'lgpio'

from gpiozero import Servo
from time import sleep

# SG90 pulse tuning
min_pw = 0.0005
max_pw = 0.0025

 




class Servosg90:
    def __init__(self, servo_pin:int) -> None:
        self.servo = Servo(18, min_pulse_width=min_pw, max_pulse_width=max_pw)
        self.SERVO_MAX = "max"
        self.SERVO_MID = "mid"
        self.SERVO_MIN = "min"
        self.SERVO_POSIBBLE_POSITON = [
            "max",
            "mid",
            "min"
            
        ]
        self.servo_position = "max"
        self.update_servo_position()
    def move_servo_to_start_position(self,)->None:
        self.servo_position = "min"
        self.update_servo_position()
		
    def change_position_acordingly(self)->None:
        servo_positon_index = self.SERVO_POSIBBLE_POSITON.index(self.servo_position)
        
        self.servo_position = self.SERVO_POSIBBLE_POSITON[servo_positon_index + 1] if servo_positon_index < (len(self.SERVO_POSIBBLE_POSITON) -1) else self.SERVO_POSIBBLE_POSITON[0]
        self.update_servo_position()
      
    
    def update_servo_position(self) ->None:
        if self.servo_position == self.SERVO_MAX:  
            self.servo.value = (10 / 90.0) - 1.0
        elif self.servo_position == self.SERVO_MIN:
            self.servo.value = (140 / 90.0) - 1.0
        elif self.servo_position == self.SERVO_MID:
            self.servo.value = (70 / 90.0) - 1.0
      
if __name__ == "__main__":
    serv = Servosg90(18)
    serv.change_position_acordingly()
    print(serv.servo_position)
    serv.change_position_acordingly()
    print(serv.servo_position)
    serv.change_position_acordingly()
    print(serv.servo_position)
    serv.change_position_acordingly()
    print(serv.servo_position)

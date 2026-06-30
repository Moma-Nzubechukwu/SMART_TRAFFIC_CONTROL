import uuid
from gpiozero import  LED #type: ignore

class Lane:
    def __init__(self, pin_dict:dict[str,int])-> None:
        self.no_of_cars_in_lane:int = 0
        self.LANE_POSSIBLE_COLORS:list[str] = [
			"red",
			"yellow",
			"green"
		]
        self.lane_id:uuid.UUID = uuid.uuid4()
        
        self.light_color:str = self.LANE_POSSIBLE_COLORS[0]
        self.green_green_light_duration_in_seconds:int = 7
        self.red_led = LED(pin_dict["red"])
        self.yellow_led = LED(pin_dict["yellow"])
        self.green_led = LED(pin_dict["green"])
        self.servo_value = pin_dict["servo_value"]
    def go(self):
        self.red_led.off()
        self.yellow_led.off()
        self.green_led.on()
    def stop(self):
        self.red_led.on()
        self.yellow_led.off()
        self.green_led.off()
    def ready_to_stop(self):
        self.red_led.off()
        self.yellow_led.on()
        self.green_led.on()
    def ready_to_go(self):
        self.red_led.on()
        self.yellow_led.on()
        self.green_led.off()

      
        
    def change_light_color(self) ->None:
        temp:int = self.LANE_POSSIBLE_COLORS.index(self.light_color)
       
        self.light_color = self.LANE_POSSIBLE_COLORS[temp + 1] if temp < 2 else self.LANE_POSSIBLE_COLORS[0]
     
	

if __name__ == "__main__":
    lane3:dict[str,int]={
      "red":25,
      "green":8,
      "yellow":7,
      }
    middle_lane: Lane = Lane(lane3)
    print(middle_lane.light_color)
    middle_lane.change_light_color()
    print(middle_lane.light_color)
    middle_lane.change_light_color()
    print(middle_lane.light_color)
    middle_lane.change_light_color()   
    print(middle_lane.light_color)
    middle_lane.change_light_color()
    print(middle_lane.light_color)
    middle_lane.change_light_color()
    print(middle_lane.light_color)
    middle_lane.change_light_color()
    middle_lane.green_led.on()

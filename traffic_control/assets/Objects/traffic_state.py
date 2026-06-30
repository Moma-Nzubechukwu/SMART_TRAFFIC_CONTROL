from assets.Objects.lane import Lane
from assets.functions.leds.turn_led import manage_light
import time

from assets.functions.generate_no_of_cars import get_number_of_cars

class Manage_lane:
    def __init__(self, pin_dict:dict[str,dict[str,int]]) -> None:
        temp_list:list[str] = list(pin_dict.keys())
        self.lane_list: list[Lane] = list(map(lambda e: Lane(pin_dict[e]), temp_list))
    
        
        
        
        pass
    def update_lane_no(self, lane_no_list:list[int|None]) ->dict[str,bool|str]:
        return_val:dict[str,bool|str] = {
                "status":True,
                "message":"Sucessful"
            }
        if not len(self.lane_list) == len(lane_no_list) :
            
            return_val = {
                "status":False,
                "message":"list lengh in consistent"
            }
        else:

            for g in range(len(self.lane_list)):
                self.lane_list[g].no_of_cars_in_lane = lane_no_list[g] or self.lane_list[g].no_of_cars_in_lane
   
        self.rearange_tolargest_first()
        return return_val
        
    def traffic_control(self,lane_obj, track, picam2,TRACK_URL, servo)-> None:
        manage_light(track, picam2,TRACK_URL, lane_obj.lane_list, servo)
        
            
    def rearange_tolargest_first(self,)->None:
        for i in range(len(self.lane_list)):
            for g in range(i, len(self.lane_list)):
                
                if self.lane_list[i].no_of_cars_in_lane <  self.lane_list[g].no_of_cars_in_lane:
                    temp:Lane = self.lane_list[i]
                    self.lane_list[i] = self.lane_list[g]
                    
                    self.lane_list[g] = temp
                    
        
    

    
if __name__ == "__main__":
    led_pins:dict[str,dict[str,int]] = {
	"lane1":{
		"red": 2,
		"green":3,
		"yellow":4
	},
	"lane2":{
		"red":17,
		"green":27,
		"yellow":22,
  
	},
 	"lane3":{
      "red":25,
      "green":8,
      "yellow":7,
      },
   	"lane3":{
      "red":5,
      "green":6,
      "yellow":13,
      },
 
}
    manage_lane :Manage_lane= Manage_lane(led_pins)
    car_no:int = 30
    
    
    while True:
        cars_in_each_lane:list[int|None] = (get_number_of_cars(4))
        print(cars_in_each_lane)
        manage_lane.rearange_tolargest_first()
        for i in manage_lane.lane_list:
            print(i.no_of_cars_in_lane,"lane")
        manage_lane.update_lane_no(cars_in_each_lane)
        manage_lane.traffic_control(1)
        for lane in manage_lane.lane_list:
            # print(lane.green_green_light_duration_in_seconds, manage_lane.lane_list.index(lane), f"no of car in lane: {lane.no_of_cars_in_lane}")
            for i in range(lane.green_green_light_duration_in_seconds):
                print(i)
                time.sleep(1)

        
        time.sleep(2)
        

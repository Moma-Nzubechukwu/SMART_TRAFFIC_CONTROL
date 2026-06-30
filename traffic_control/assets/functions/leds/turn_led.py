from assets.Objects.lane import Lane
def manage_light(track, picam2,TRACK_URL, lane_list:list[Lane], servo)-> None:
    print("running......")
    for lane1 in lane_list:
        lane1.stop()
    for lane in lane_list:
        servo.value = (lane.servo_value / 90.0) - 1.0
        traffic_mode = "pass"
        initial_track = track(
            picam2,
            TRACK_URL
        )
        buses_id = [bus_id["id"] for bus_id in initial_track['buses']]
        cars_id = [car_id["id"] for car_id in initial_track['cars']]
        while True:
            tracking = track(
            picam2,
            TRACK_URL
        )
            print(tracking)

            #for i in max(initial_track['buses'], initial_track['cars']):
            filterd_bus_list = list(filter(lambda x: x["id"] in buses_id, tracking['buses']))
            filterd_car_list = list(filter(lambda x: x["id"] in cars_id, tracking['cars']))
            print(len(filterd_bus_list) + len(filterd_car_list))
            if len(filterd_bus_list) + len(filterd_car_list) > 1:
                lane.go()
                for lane1 in lane_list:
                    if not lane1 == lane:
                        
                        lane1.stop()
                print(f"lane{lane_list.index(lane)}")
            elif 0 < len(filterd_bus_list) + len(filterd_car_list) < 2:
                print("one car found")
                lane.ready_to_stop()
                if not lane_list.index(lane) == len(lane_list) - 1:
                    
                    
                    lane_list[lane_list.index(lane) + 1].ready_to_go()
                else:
                    lane_list[0].ready_to_go()
            else:
                print("no car found")
                lane.stop()
                break
                
                
            
                 
            



"""
{'bus_present': False,
 'buses': [],
 'car_present': False,
 'cars': [],
 'total': 0}
 
 
 
  obj = {
                "id": track_id,
                "confidence": conf,
                "bbox": [x1, y1, x2, y2]
            }
"""

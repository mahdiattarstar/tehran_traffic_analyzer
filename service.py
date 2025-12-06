from selector import RouteRepository
from collections import Counter

class Route:
    """OOP representation of a route"""
    def __init__(self,start_point,end_point,vehicles):
        self.start_point=start_point
        self.end_point=end_point
        self.vehicles=vehicles  
     

    def __repr__(self):
        return f'routes {self.start_point} -> {self.end_point} {self.vehicles}'
    


class TehranTrafficAnayizer:
    """Processes raw DB data into objects or business-ready info"""
    def __init__(self,db_config):
        self.repo=RouteRepository(db_config)

    def get_shared_routes(self):
        self.raw_data=self.repo.get_shared_routes()
        return self.raw_data
         # convert tuples into Route object

 
    def sorted_by_percentages(self):
        list=[]
         
#for start,end,vehicle,number in self.raw_data:
             
    #     return [Route(start,end,Counter(passes),number)for start,end,passes,number in self.raw_data]
        for start,end,vehicle,number in self.raw_data:
            counter_of_vehicle=Counter(vehicle)
            percentages={k:v/number * 100 for k,v in counter_of_vehicle.items()}#dict comprehension
            list.append([Route(start,end,percentages)])
            
        return list














    
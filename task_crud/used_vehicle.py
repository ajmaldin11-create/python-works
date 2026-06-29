class vehicle:
    def __init__(self):
        self.vehicle=[]
    def post(self,**kwargs):
        self.vehicle.append(kwargs)
        print("vehicle has been updated")
    def get(self):
        print(self.vehicle)
    def retrieve(self,id=None):
        data=[v for v in self.vehicle if v["id"]==id][0]
        print(data)
    def put(self,id=None,**kwargs):
        vehicle=[v for v in self.vehicle if v["id"]==id][0]
        vehicle.update(kwargs)
        print("vehicle has been updated")
    def delete(self,id=None):
        vehicle=[v for v in self.vehicle if v["id"]==id][0]
        self.vehicle.remove(vehicle)
        print("vehicle has been deleted")

vehicle_instance=vehicle()
vehicle_instance.post(id=1,running=14000,condition="good",location="trissur",model="fortuner")
vehicle_instance.post(id=2,running=11000,condition="good",location="palakkad",model="bmw")
vehicle_instance.post(id=3,running=1200,condition="new",location="malappuram",model="porsche")
vehicle_instance.get()
vehicle_instance.retrieve(id=1)
vehicle_instance.put(id=1,model="fortuner 2024")
vehicle_instance.delete(id=2)
vehicle_instance.get()
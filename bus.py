class vehicle:
    def __init__(self,name,ms,miles):
        self.name = name
        self.ms = ms
        self.miles = miles
class bus(vehicle):
    pass
schoolbus = bus("School bus.","60 mph.",21093)
print("The name of this bus is",schoolbus.name,"This bus's max speed is",schoolbus.ms,"This bus has driven",schoolbus.miles,"miles in its lifetime")
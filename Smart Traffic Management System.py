#Parent class
class TrafficDevice:
    def activate(self):
        print("Switching on Traffic Device")

#Child classes
class TrafficLight(TrafficDevice):
    def activate(self):
        print("Switching to next light")

class SpeedCamera(TrafficLight):
    def activate(self):
        print("Monitoring speed of vehicles")

class PedestrianSignal(TrafficDevice):
    def activate(self):
        print("Pedestrian signal detected")

#New class without modifying the activation loop
class EmergencySiren(TrafficDevice):
    def activate(self):
        print("Attention!!! Please clear the road!")
Devices = [
    TrafficLight(),
    SpeedCamera(),
    PedestrianSignal(),
    EmergencySiren(),
]

for device in Devices:
    device.activate()
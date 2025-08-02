class Vehicle:
    def move(self):
        print("Vehicle is moving")

class Car(Vehicle):
    def move(self):
        print("Driving on the road 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying in the sky ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing on the water 🚢")

# Polymorphism in action
def travel(vehicle):
    vehicle.move()

# Create objects
v1 = Car()
v2 = Plane()
v3 = Boat()

# Use the same interface
travel(v1)
travel(v2)
travel(v3)

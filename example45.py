class vehicle():
    def start(self):
        print("Vehicle starts")

class car(vehicle):
    def start(self):
        print("Car starts")

c=car()
c.start()

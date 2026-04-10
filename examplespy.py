class vehicle():
    def __init__(self,start):
        self.start=start

class car(vehicle):
    def __init__(self):
        super().__init__(start)
        self.start=start

    def display(self):
        print("Vehicle started")

c1=car
c1.display()
    

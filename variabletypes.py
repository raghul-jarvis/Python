class phone:
    def __init__(self,brand,price,charger):
        self.brand=brand
        self.price=price
        self.charger=charger
    def display(self):
        print("Brand:",self.brand)
        print("Price:",self.price)
        print("Charger:",self.charger)

  samsung.display()
        

redmi=phone("Redmi","10000","B Type")
redmi.display()

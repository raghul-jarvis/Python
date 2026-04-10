class dad():
    def phone(self):
        print("Dads phone")
class mom(dad):
    def sweet(self):
        print("Moms sweet")
class son(dad,mom):
    def laptop(self):
        print("Sons Laptop")
ram=son()
ram.phone()
ram.sweet()

m1=mom()                                                              
m1.phone()

        

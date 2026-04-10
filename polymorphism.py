class animal():
    def sound(self):
        print("Animal makes sound")

class dog(animal):6
    def sound(self):
        print("Dog barks")

class birds(animal):
    def sound(self):
        print("Birds chirping")

b1=birds()
b1.sound()              
        

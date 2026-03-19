class animal():
    def sound(self):
        print("Animal makes sound")

class dog(animal):
    def sound(self):
        print("Dog barks")

class bird(animal):
    def sound(self):
        print("Birds sing")

a1=dog()
a1.sound()
b1=bird()
b1.sound()

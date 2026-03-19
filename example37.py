#mutilevel inheritance
class gandpa():
    def phone(self):
        print("Grandpa phone")

class dad(gandpa):
    def money(self):
        print("Dad's money")

class son(dad):
    def laptop(self):
        print("Son's laptop")

ram=son()
ram.phone()


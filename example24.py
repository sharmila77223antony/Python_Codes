class goa:
    name=""
    drink=""
    def party(self):
        print("Let's party")
    def beach(self):
        print("Enjoy the beach")
ramesh=goa()
suresh=goa()
ramesh.party()
suresh.beach()
ramesh.name="sham"
suresh.name="suresh"
print(ramesh.name)
print(suresh.name)
ramesh.drink="yes"
suresh.drink="no"
print(ramesh.drink)
print(suresh.drink)

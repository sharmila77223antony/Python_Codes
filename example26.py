class laptop:
    def __init__(self):#self->denote the current object keyword
        #__init__ ->iT is a constructor it access when the object is created
        self.ram=""
        self.pros=""
    def dis(self):
        print("ram:",self.ram)
        print("processor:",self.pros)
hp=laptop()
hp.ram="8GB"
hp.pros="i5"
hp.dis()#hp.dis(hp)
dell=laptop()
dell.ram="16GB"
dell.pros="i7"
dell.dis()#dell.dis(dell)
#class laptop:
#pass
#pass keyword used for display any error in empty class

class company():
    def __init__(self):
        self._cname="Google"
        #__It become private variable ie)It it not changable by creating object
        #It only acccessable by the method present in class

    def dis(self):
        print(self._cname)

class B(company):
    pass
c=B()
#c.cname="gooooooooooooooogle"
print(c._cname)

class Father :
    def property(self) :
        print("Father owns a property")
    
    def business(self):
        print("Father has a Business")
class son(Father ):
    def study(self):
        print("Son is Studing")
class Daughter(Father):
    def dance(self):
        print("Daughter is Dancing")

class Grandchild(son, Daughter):
    def play(self):
        print("Grandchild is Playing the Game") 

G = Grandchild()
G.property()
G.business()
G.study()
G.dance()
G.play()

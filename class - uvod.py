class Dog:
    def __init__(self,name,age): #konstruktor
        self.name = name # <--- Data
        self.age = age # <--- Data
    def sound(self):
        print("štek")
    #setter
    def setName(self,name):
        self.name = name
    #getter
    def getName(self,name):
        return self.name
pes1 = Dog("Cigo", 6)
pes2 = Dog("Nigo", 12)
pes1.sound()
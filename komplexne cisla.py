class Komplexne:
    def __init__(self,realne,imaginarne):
        self.realne = realne
        self.imaginarne = imaginarne

    def abs(self):
        return (self.realne**2 + self.imaginarne**2)**0.5

    def __add__(self, other):
        return Komplexne(self.realne + other.realne, self.imaginarne + other.imaginarne)

    def __str__(self):
        if self.imaginarne >= 0:
            return f"{self.realne}+{self.imaginarne}i"
        else:
            return f"{self.realne}{self.imaginarne}i"

    def __mul__(self, other):
        return Komplexne(self.realne*other.realne - self.imaginarne*other.imaginarne,self.realne*other.imaginarne + self.imaginarne*other.realne)

    #def __truediv__(self, other):

k1 = Komplexne(3,5)
k2 = Komplexne(2,1)
k3 = k1 + k2
print(k3)
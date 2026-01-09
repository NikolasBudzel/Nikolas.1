import random

class Priserka:
    def __init__(self,generation=0):
        self.dna = []
        self.stamina = 0
        if generation == 0:
            for i in range(10):
                self.dna.append(random.randint(0,9))
        self.stamina = self.dna.count(5) #toto je nase pravidlo
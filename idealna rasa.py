import random
kmen = []
class Priserka:
    def __init__(self, generation=0):
        self.dna = []
        self.generation = generation

        if generation == 0:
            for _ in range(10):
                self.dna.append(random.randrange(0, 10))

        self.stamina = self.dna.count(5)

    def __str__(self):
        return str(self.dna)

    def __add__(self, other):
        baby = Priserka(self.generation + 1)

        for i in range(len(self.dna)):
            if random.random() < 0.9:  # kríženie
                baby.dna.append(random.choice([self.dna[i], other.dna[i]]))
            else:  # mutácia
                baby.dna.append(random.randrange(0, 10))

        baby.stamina = baby.dna.count(5)
        return baby

for priserka in range(10):
    kmen.append(Priserka())

for gen in range(1000):
    kmen.sort(key= lambda priserka: priserka.stamina, reverse=True) # ZORADENIE PODLA STAMINY(pocet 5 v priserke)
    del kmen[5:]
    for i in range(5):
        matka = random.choice(kmen)
        tato = random.choice(kmen)
        novy = matka + tato
        kmen.append(novy)
    print(f"---------------GEN {gen}---------------")
    for priserka in kmen:
        print(priserka)





# adam = Priserka()
# eva = Priserka()
# kain = adam + eva
# abel = adam + eva
#
# print(f"adam : {adam}")
# print(f"eva : {eva}")
# print(f"kain : {kain}")
# print(f"abel : {abel}")
# print(adam.stamina)
# print(eva.stamina)
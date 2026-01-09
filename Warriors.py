class Warrior:
    def __init__(self,health=50,attack=5):
        self.health = health
        self.attack = attack
        self.is_alive = True

    def hit(self,other):
        other.health -= self.attack
        if other.health <= 0:
            other.is_alive = False

    def __str__(self):#debugovanie
        return f"Zdravie: {self.health}, Útok: {self.attack}, žijem? {self.is_alive}"

class Knight(Warrior):
    def __init__(self,attack=7):
        super().__init__(50,attack) # volanie konstruktora z predchadzajucej triedy

class Army:
    def __init__(self):
        self.warriors = []

    def add_units(self,unit,count):
        for i in range(count):
            self.warriors.append(unit())

class Battle:

    def fight1v1(self,w1,w2):
        while w1.is_alive and w2.is_alive:
            w1.hit(w2)
            print("obeť",w2.is_alive)
            if not(w2.is_alive):
                return True
            w2.hit(w1)
            print("obeť", w1.is_alive)
            if not(w1.is_alive):
                return False

    def fight(self,a1,a2):
        while len(a1.warriors)>0 and len(a2.warriors)>0:
            if self.fight1v1(a1.warriors[0],a2.warriors[0]):
                a2.warriors.pop(0)
            else:
                a1.warriors.pop(0)


p1 = Warrior()

p2 = Knight()

# def fight(w1,w2):
#     while w1.is_alive and w2.is_alive:
#         w1.hit(w2)
#         print("obeť",w2.is_alive)
#         if not(w2.is_alive):
#             return True
#         w2.hit(w1)
#         print("obeť", w1.is_alive)
#         if not(w1.is_alive):
#             return False

# def fight(w1, w2):
#     kolo = 1
#     # Vypiseme pociatocny stav (DEBUG)
#     print(f"--- Štart súboja ---")
#     print(f"Bojovník 1 (Warrior - w1): {w1}")
#     print(f"Bojovník 2 (Knight - w2): {w2}")
#     print("--------------------")
#
#     while w1.is_alive and w2.is_alive:
#         print(f"\n--- Kolo {kolo} ---")
#
#         # 1. Útok w1 na w2
#         w1.hit(w2)
#         print(f"-> {type(w1).__name__} útočí (DMG: {w1.attack}).")
#
#         # Vypiseme stav zasiahnutej obete
#         print(f"Stav w2: {w2}")
#
#         if not (w2.is_alive):
#             print(f"*** VÍŤAZ: {type(w1).__name__} (w1) ***")
#             return True
#
#         # 2. Útok w2 na w1
#         w2.hit(w1)
#         print(f"-> {type(w2).__name__} útočí (DMG: {w2.attack}).")
#
#         # Vypiseme stav zasiahnutej obete
#         print(f"Stav w1: {w1}")
#
#         if not (w1.is_alive):
#             print(f"*** VÍŤAZ: {type(w2).__name__} (w2) ***")
#             return False
#
#         kolo += 1

# print(fight(p1,p2))
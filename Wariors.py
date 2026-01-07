class Warrior:
    def __init__(self):
        self.health = 50
        self.attack = 5
        self._max_health = self.health

    @property
    def is_alive(self):
        return self.health > 0

    def hit(self, other):
        damage = self.attack - getattr(other, 'defense', 0)
        if damage > 0:
            other.health -= damage

            vampirism = getattr(self, 'vampirism', 0)
            if vampirism > 0:
                heal = damage * vampirism // 100
                self.health = min(self.health + heal, self._max_health)


class Knight(Warrior):
    def __init__(self):
        super().__init__()
        self.attack = 7


class Defender(Warrior):
    def __init__(self):
        super().__init__()
        self.health = 60
        self.attack = 3
        self.defense = 2
        self._max_health = self.health


class Vampire(Warrior):
    def __init__(self):
        super().__init__()
        self.health = 40
        self.attack = 4
        self.vampirism = 50
        self._max_health = self.health


def fight(unit_1, unit_2):
    while unit_1.is_alive and unit_2.is_alive:
        unit_1.hit(unit_2)
        if not unit_2.is_alive:
            return True
        unit_2.hit(unit_1)
        if not unit_1.is_alive:
            return False


class Army:
    def __init__(self):
        self.units = []

    def add_units(self, unit_class, count):
        for _ in range(count):
            self.units.append(unit_class())


class Battle:
    def fight(self, army1, army2):
        i = j = 0

        while i < len(army1.units) and j < len(army2.units):
            if fight(army1.units[i], army2.units[j]):
                j += 1
            else:
                i += 1

        return i < len(army1.units)

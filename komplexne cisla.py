class Komplex:
    def __init__(self, real, img):
        self.real = real
        self.img = img

    def abs(self):
        return (self.real ** 2 + self.img ** 2) ** 0.5

    def __add__(self, other):
        return Komplex(self.real + other.real, self.img + other.img)

    def __str__(self):
        if self.img == 0:
            return f"{self.real}"
        elif self.img > 0:
            return f"{self.real}+{self.img}i"
        else:
            return f"{self.real}{self.img}i"

    def __mul__(self, other):
        return Komplex(
            self.real * other.real - self.img * other.img,
            self.real * other.img + self.img * other.real
        )

    def __truediv__(self, other):
        denominator = other.real ** 2 + other.img ** 2

        if denominator == 0:
            raise ZeroDivisionError("Delenie komplexnym cislom (0+0i) nie je definovane")

        return Komplex(
            (self.real * other.real + self.img * other.img) / denominator,
            (self.img * other.real - self.real * other.img) / denominator
        )


k1 = Komplex(5, 6)
k2 = Komplex(7, 8)

print(f"k1: {k1}")
print(f"k2: {k2}")
print(f"Absolutna hodnota k1: {k1.abs()}")
print(f"k1 + k2: {k1 + k2}")
print(f"k1 * k2: {k1 * k2}")
print(f"k1 / k2: {k1 / k2}")
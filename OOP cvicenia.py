class Vehicle:
    def __init__(self,max_speed,mileage,name):
        self.max_speed = max_speed
        self.mileage = mileage
        self.name = name

class Bus(Vehicle):
    counter = 0 # vieme nastavit counter ktory sa da individualne nastavovat pre kazdu instanciu bus1,bu2...
    def __init__(self,name,max_speed,mileage,capacity=50):
        super().__init__(name,max_speed,mileage)
        self.capacity = capacity

bus1 = Bus("a",100,1000)
bus2 = Bus("b",100,2000)
Bus.counter += 1

# print(bus1.counter)
# bus1.counter += 1
# print(bus2.counter)
# print(bus1.counter)

class Shape:
    def area(self):
        raise NotImplementedError

class Rectangle(Shape):
    def __init__(self,a,b):
        self.a = a
        self.b = b
    def area(self): #pretazenie
        return  self.a * self.b

class Circle(Shape):
    pi = 3.1415926538
    def __init__(self,radius):
        self.radius = radius
    def area(self):
        return self.radius**2*self.pi

class Triangle(Shape):
    def __init__(self,a,b,c):
        self.a = a
        self.b = b
        self.c = c
    def area(self):
        s = (self.a+self.b+self.c)/2
        return (s*(s-self.a)*(s-self.b)*(s-self.c))**0.5

r = Rectangle(5,4)
c = Circle(3)
t = Triangle(3,4,5)

objekty = [r,c,t]
for objekt in objekty:
    print(objekt.area())
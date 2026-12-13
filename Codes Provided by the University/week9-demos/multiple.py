class Animal:
    def __init__(self, name):
        self.name = name

class SeaAnimal (Animal):
    def swim(self):
        print(self.name + "is swimming!")

class LandAnimal (Animal):
    def walk(self):
        print(self.name + "is walking")

class Amphibian(SeaAnimal, LandAnimal):
     pass


frog = Amphibian("Kermit")

frog.walk()
frog.swim()

print(frog)


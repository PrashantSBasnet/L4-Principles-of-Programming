class Animal:
  def __init__(self, name=None):
    self.name = name
  
  def eat(self):
      print("%s is eating!" % self.name)


class Cat(Animal):
    def meow(self):
        print("%s is meowing." % self.name)

c = Cat ("Bella")

c.eat()
c.meow()

print(issubclass(Cat, Animal))

print(issubclass(Animal, Cat))

print(isinstance(c, Cat))

print(isinstance(c,Animal))

a = Animal()

print(isinstance(a, Cat))


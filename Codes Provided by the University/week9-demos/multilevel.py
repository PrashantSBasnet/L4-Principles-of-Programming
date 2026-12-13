
class Animal:
  def __init__(self, name=None):
    self.name = name
  
  def eat(self):
      print("%s is eating!" % self.name)


class Cat(Animal):
    def meow(self):
        print("%s is meowing." % self.name)


class Tiger(Cat):
    def swim(self):
        print("%s is swimming." % self.name)

c = Cat("Bella")
t = Tiger("Tony")

c.eat()
c.meow()

t.eat()
t.meow()
t.swim()

# c.swim() # NB this will throw an error
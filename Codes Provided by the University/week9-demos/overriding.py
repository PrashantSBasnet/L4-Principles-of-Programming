# Base class

class Animal:
  def __init__(self, name=None):
    self.name = name
  
  def eat(self):
      print(self.name + " eats food")

# Subclass
class Cat(Animal): 

    # Override the eat method
    def eat(self):
        # Use super() if you want to call a method from 
        # the superclass (e.g. eat before it was overriden)
       
        # super().eat()
        print(self.name + " eats meat!")

# Subclass (NB overriden methods are inherited)
class Tiger(Cat):
    pass

c = Cat("Bella")
c.eat()

t = Tiger("Tony")
t.eat()
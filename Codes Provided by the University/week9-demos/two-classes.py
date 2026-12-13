class Animal:
  def __init__(self, name=None, age=None):
      self.name = name
      self.age = age

  def getAge(self):
      return self.age

# subclass 1 (cat)

class Cat(Animal): 

    def meow(self):
      print(self.name + " is meowing!")


# subclass 2 (bird)

class Bird(Animal):

    def fly(self):
      print(self.name+" is flying!")


c = Cat("Bela", 1.0)
print(c.name + " is aged ", end="")
print(c.getAge())
c.meow()

b = Bird("Happy", 1.5)
print(b.name + " is aged ", end="")
print(b.getAge())
b.fly()

# NB Errors   
# b.meow()
# c.fly()



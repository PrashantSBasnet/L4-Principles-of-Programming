#Base class
class Animal:
  #constructor
  def __init__(self, name=None):
    self.__name = name
    
  def getName(self):
      return self.__name

  def sound(self):
      print("Unknown sound")

#sub class 1
class Cat(Animal): 
    def __init__(self, name = None):
        super().__init__(name)

    def sound(self):
        print(self.getName()        +"...meowing!")
     
#sub class 2
class Bird(Animal): 
    def __init__(self, name = None):
        super().__init__(name)

    def sound(self):
         print(self.getName()+"...tweeting!")

c = Cat("Bela") 
c.sound()

b = Bird("Happy")
b.sound()

a = Animal()
a.sound()
print("Type of a: %s" % type(a))

a = c
a.sound()
print("Type of a: %s" % type(a))

a = b
a.sound()
print("Type: of a %s" % type(a))

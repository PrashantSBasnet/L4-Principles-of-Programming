from abc import *
#Base class
class Animal(ABC):
  #constructor
  def __init__(self, name=None):
    self.__name = name
    
  def getName(self):
      return self.__name

  @abstractmethod
  def sound(self):
      pass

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

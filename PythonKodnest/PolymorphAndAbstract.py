from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def eat(self):
        pass
    @abstractmethod
    def sleep(self):
        pass
    def move(self):
        pass

class Tiger(Animal):
    def eat(self):
        print("Tiger is eating")
    def sleep(self):
        print("Tiger is sleeping")
    def move(self):
        print("Tiger is moving")

class Dog(Animal):
    def eat(self):
        print("Dog is eating")
    def sleep(self):
        print("Dog is sleeping")
    def move(self):
        print("Dog is moving")

class Monkey(Animal):
    def eat(self):
        print("Monkey is eating")
    def sleep(self):
        print("Monkey is sleeping")
    def move(self):
        print("Monkey is moving")

def flex(o) :
    o.eat()
    o.sleep()
    o.move()

flex(Monkey())
flex(Dog())
flex(Tiger())
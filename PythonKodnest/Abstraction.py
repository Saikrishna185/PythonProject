from abc import ABC, abstractmethod

#Rule 1 - we can create an object of empty abstract class
class Animal(ABC):
    pass
a = Animal()

#Rule 2 - If  abstract class contains abstract we cannot create an object
class Animal(ABC):
    @abstractmethod
    def eat(self):
        pass

# a1 = Animal()

#Rule 3 - If abc class contain methods object can be created
class Animal(ABC):
    def sleep(self):
        print("Sleeping")

a1 = Animal()
a1.sleep()

#Rule 4 - If class is derived from abstract class and not given body for all the abstract methods child class should provide the body and child class object should be created.
class Animal(ABC):
    @abstractmethod
    def eat(self):
        pass
    def sleep(self):
        print("Animal Sleeping")

class Child(Animal):
    def eat(self):
        print("Child eating")

a2 = Child()
a2.sleep()
a2.eat()
class Person:
    def __init__(self, name, password):
        self.name = name
        self.__password = password

    def getpwd(self):
        return self.__password

    def setpwd(self, password):
        self.__password = password

p = Person("Shivam", "123")
print(p.name)
#print(p.__password)
print(p.getpwd())

p.setpwd("789")
print(p.getpwd())


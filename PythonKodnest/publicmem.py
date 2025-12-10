class Demo:
    def __init__(self):
        self.name = "Raj"

demo = Demo()
print(demo.name) # Inside the same class

class Demo1(Demo):
    def disp(self):
        print(self.name) # Inside the child class

demo1 = Demo1()
print(demo1.name)

class Demo2:
    @staticmethod
    def disp():
        print(demo.name) # Outside the class

demo2 = Demo2()
demo2.disp()
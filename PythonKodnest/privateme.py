class Demo:
    def __init__(self):
        self.__name = "Raj"
    def display(self):
        print(self.__name)

demo = Demo()
demo.display() # Inside the same class
print(demo._Demo__name)
"""
NameMangling - _ClassName__variable, process of giving new name to a private variables in the format where we can access directly.
"""

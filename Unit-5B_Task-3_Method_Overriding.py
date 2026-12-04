class Shape:
    def area(self):
        print("Undefined")

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        print("Square:", self.side * self.side)

s1 = Shape()
s2 = Square(16)
s1.area()
s2.area()
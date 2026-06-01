#q5:Polymorphism
class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


r = float(input("Enter radius: "))
circle = Circle(r)

l = float(input("Enter length: "))
w = float(input("Enter width: "))
rectangle = Rectangle(l, w)

for shape in [circle, rectangle]:
    print("Area =", shape.area())
class Shape:
    def area(self):
        return 0

class Rectangle(Shape):
    def area(self):
        return self.length * self.width

a, b = map(int, input().split())

r = Rectangle()
r.length = a
r.width = b

print(r.area())

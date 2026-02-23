class Shape:
    def area(self):
        return 0

class Square(Shape):
    def area(self):
        return self.length * self.length

n = int(input())
s = Square()
s.length = n
print(s.area())

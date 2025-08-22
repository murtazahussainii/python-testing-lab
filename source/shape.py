import math

class Shape:
    def area(self):
        return self._area()
    
    def perimeter(self):
        return self._perimeter()
    
class circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def _area(self):
        return math.pi * self.radius ** 2
    
    def _perimeter(self):
        return 2 * math.pi * self.radius
    
class rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)
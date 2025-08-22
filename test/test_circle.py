import source.shape as shape
import math

class Test_circle():


    def setup_method(self, method):
        print(f"Setting up for {method}")
        self.circle = shape.circle(10)

    def teardown_method(self, method):
        print(f"Tearing down for {method}")
        del self.circle

    def test_area(self):
            assert self.circle.area() == math.pi * self.circle.radius ** 2

    def test_parimeter(self):
            assert self.circle.perimeter() == 2 * math.pi * self.circle.radius

import pytest
import source.shape as shape

def test_area():
    rectangle = shape.rectangle(5, 10)
    assert rectangle.area() == 10 * 5

def test_perimeter():
    rectangle = shape.rectangle(5, 10)
    assert rectangle.perimeter() == 2 * (5 + 10)
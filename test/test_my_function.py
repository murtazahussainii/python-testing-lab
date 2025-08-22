import pytest
import source.myFunctions as myFunctions

def test_my_function():
    result = myFunctions.add(5, 9)
    assert result == 14 

def test_division():
    result = myFunctions.division(10, 10)
    assert result == 1

def test_division_by_zero():
    with pytest.raises(ValueError):
        myFunctions.division(10, 0)
        
def test_string_addition():
    result = myFunctions.add("I like ", "Burgers")
    assert result == "I like Burgers"
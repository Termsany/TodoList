import pytest

def test_add():         
    assert 1 + 1 == 2  

def test_subtract():    
    assert 5 - 3 == 2     

def test_multiply():
    assert 4 * 2 == 8

def test_divide():
    assert 8 / 2 == 4

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        _ = 1 / 0          

def test_power():
    assert 2 ** 3 == 8 

def test_sqrt():
    assert 16 ** 0.5 == 4     


def test_factorial():  
    assert 5 * 4 * 3 * 2 * 1 == 120





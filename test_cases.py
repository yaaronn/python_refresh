test cases
code_logic.py
def divide(a,b):
    try:
        return a/b
    except ZeroDivisionError:
        return "cannot divide by zero"

test_code.py
from code_logic import divide

def test_divide_regular():
    assert divide(6, 2) = 3.0

test_divide_regular()
    
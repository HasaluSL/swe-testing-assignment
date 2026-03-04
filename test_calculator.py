from calculator import add, subtract, multiply, divide, clear


def test_add():
    assert add(5,3) == 8


def test_subtract():
    assert subtract(10,4) == 6


def test_multiply():
    assert multiply(6,7) == 42


def test_divide():
    assert divide(10,2) == 5


def test_divide_by_zero():
    assert divide(5,0) == "Error"


def test_negative_numbers():
    assert add(-2,-3) == -5

def test_full_operation():
    result = add(5,3)
    assert result == 8


def test_clear_after_operation():
    result = add(4,4)
    result = clear()
    assert result == 0


def test_decimal_numbers():
    assert multiply(2.5,2) == 5


def test_clear():
    assert clear() == 0
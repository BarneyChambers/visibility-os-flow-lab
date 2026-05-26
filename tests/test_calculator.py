from flow_lab.calculator import add, multiply, subtract


def test_adds_numbers():
    assert add(2, 3) == 5


def test_multiplies_numbers():
    assert multiply(2, 3) == 6


def test_subtracts_numbers():
    assert subtract(5, 3) == 2

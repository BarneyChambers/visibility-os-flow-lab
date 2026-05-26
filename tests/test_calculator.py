from flow_lab.calculator import add, multiply


def test_adds_numbers():
    assert add(2, 3) == 5


def test_adds_negative_numbers():
    assert add(-2, 3) == 1


def test_multiplies_numbers():
    assert multiply(2, 3) == 6

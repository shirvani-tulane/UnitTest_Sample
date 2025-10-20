from fibonacci import fibonacci

def test_fibonacci_5():
    assert fibonacci(5) == [0, 1, 1, 2, 3]

def test_fibonacci_1():
    assert fibonacci(1) == [0]

def test_fibonacci_0():
    assert fibonacci(0) == []

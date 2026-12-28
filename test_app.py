from app import greet, add


def test_greet():
    assert greet("World") == "Hello, World!"
    assert greet("CI") == "Hello, CI!"


def test_add():
    assert add(1, 2) == 3
    assert add(-1, 1) == 0
    assert add(0, 0) == 0

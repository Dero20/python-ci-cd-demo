from app.main import greet, add

def test_greet():
    assert greet('Faraz') == 'Hello, Faraz'

def test_add():
    assert add(2, 3) == 5
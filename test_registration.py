
from registration import calculate_fee

def test_student():
    assert calculate_fee("student", 2) == 1000

def test_faculty():
    assert calculate_fee("faculty", 3) == 3000

def test_industry():
    assert calculate_fee("industry", 2) == 3000

def test_invalid():
    assert calculate_fee("other", 2) == 0

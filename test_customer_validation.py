from customer_validation import validate_customer


def test_tc01_valid_customer():
    assert validate_customer(101, "Ravi", 25) == "Valid"


def test_tc02_invalid_customer_id():
    assert validate_customer(-1, "Ravi", 25) == "Invalid"


def test_tc03_empty_customer_name():
    assert validate_customer(102, "", 30) == "Invalid"


def test_tc04_invalid_age():
    assert validate_customer(103, "Kumar", -5) == "Invalid"


def test_tc05_valid_customer_suresh():
    assert validate_customer(104, "Suresh", 40) == "Valid"
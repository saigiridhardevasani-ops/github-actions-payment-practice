from app import process_payment

def test_valid_payment():
    assert process_payment(500) == "Payment successful"

def test_invalid_payment():
    assert process_payment(0) == "Invalid payment amount"
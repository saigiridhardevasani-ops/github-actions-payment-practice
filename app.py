def process_payment(amount):
    if amount > 0:
        return "Payment successful"
    return "Invalid payment amount"

print(process_payment(500))
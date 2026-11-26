def validate_customer(customer_id, customer_name, age):
    if not isinstance(customer_id, int) or customer_id <= 0:
        return "Invalid"
    if not isinstance(customer_name, str) or not customer_name.strip():
        return "Invalid"
    if not isinstance(age, int) or age < 0:
        return "Invalid"
    return "Valid"
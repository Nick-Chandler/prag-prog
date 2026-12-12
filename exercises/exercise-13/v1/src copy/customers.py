def format_customer(firstName, lastName, email_address):
    displayName = f"{firstName} {lastName}".strip()
    normalized_email = email_address.strip().lower()
    return {"name": displayName, "email": normalized_email}


def find_active_customers(customers):
    activeCustomers = []
    for customer in customers:
        isActive = customer.get("active", False)
        if isActive:
            activeCustomers.append(customer)
    return activeCustomers

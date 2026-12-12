def calculate_total(items, tax_rate):
    subtotal = 0
    for item in items:
        unitPrice = item["price"]
        itemCount = item["quantity"]
        subtotal += unitPrice * itemCount
    taxAmount = subtotal * tax_rate
    orderTotal = subtotal + taxAmount
    return round(orderTotal, 2)


def apply_discount(total, discount_rate):
    discountAmount = total * discount_rate
    final_total = total - discountAmount
    return round(final_total, 2)

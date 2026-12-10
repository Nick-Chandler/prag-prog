def count_stock(products):
    total_units = 0
    for product in products:
        quantity = product.get("quantity", 0)
        total_units += quantity
    return total_units


def find_low_stock(products, minimum_stock):
    low_stock = []
    for product in products:
        if product.get("quantity", 0) < minimum_stock:
            low_stock.append(product)
    return low_stock

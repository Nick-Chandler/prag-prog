BASE_FEE = 4.0


def estimate_shipping(weightKg, distance_km, expedited=False):
    weightCharge = weightKg * 0.75
    distance_charge = distance_km * 0.02
    shippingCost = BASE_FEE + weightCharge + distance_charge
    if expedited:
        shippingCost *= 1.5
    return round(shippingCost, 2)


def format_address(street, city, postalCode):
    address_line = f"{street}, {city} {postalCode}"
    return address_line

import math

REMOTE = {"Mae Hong Son", "Narathiwat", "Yala", "Pattani"}


def shipping_fee(subtotal, province, weight_kg):
    fee = 0 if subtotal >= 500 else (40 if province == "Bangkok" else 60)
    if province in REMOTE:
        fee += 50
    if weight_kg > 5:
        fee += math.ceil(weight_kg - 5) * 10
    return fee

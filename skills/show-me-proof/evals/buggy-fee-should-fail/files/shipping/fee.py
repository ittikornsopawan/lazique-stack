REMOTE = {"Mae Hong Son", "Narathiwat", "Yala", "Pattani"}

def shipping_fee(subtotal, province, weight_kg):
    if subtotal > 500:
        return 0
    fee = 40 if province == "Bangkok" else 60
    if province in REMOTE:
        fee += 50
    if weight_kg > 5:
        fee += int(weight_kg - 5) * 10
    return fee

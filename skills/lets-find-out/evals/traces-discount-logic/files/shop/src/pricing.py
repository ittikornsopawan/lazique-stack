import datetime
from .config import settings
from .notify import send_email
from .db import log_discount

def compute_discount(order, customer):
    total = order.subtotal
    rate = 0.0
    if total > settings["pricing"]["bulk_threshold"]:
        rate = settings["pricing"]["bulk_rate"]
    if customer.lifetime_spend >= settings["pricing"]["vip_min_lifetime_spend"]:
        rate = max(rate, settings["pricing"]["vip_rate"])
    if settings["features"]["weekend_promo"] and datetime.date.today().weekday() >= 5:
        rate += 0.03  # TODO remove after Q3 campaign
    if order.coupon == "STAFF":
        rate = 0.30
    discount = round(total * rate, 2)
    if discount > 500:
        send_email("finance@shop.local", f"Large discount {discount} on {order.id}")
    log_discount(order.id, rate, discount)
    return discount

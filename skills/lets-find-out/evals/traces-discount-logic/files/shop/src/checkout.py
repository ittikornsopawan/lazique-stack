from .pricing import compute_discount

def checkout(order, customer):
    discount = compute_discount(order, customer)
    order.total = order.subtotal - discount
    return order

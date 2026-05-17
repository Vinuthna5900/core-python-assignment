def total_price(cart_items):

    if not cart_items:
        return "Cart is empty"
    total=0
    for items in cart_items:
        total+=cart_items[items]
    if len(cart_items) > 5:
        discount = total * 0.1
        total -= discount
    return total
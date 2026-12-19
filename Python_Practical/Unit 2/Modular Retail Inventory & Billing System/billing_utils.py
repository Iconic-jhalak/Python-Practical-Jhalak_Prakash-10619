def calc_discount(subtotal):
    if subtotal >= 2000:
        return subtotal * 0.15
    elif subtotal >= 1000:
        return subtotal * 0.10
    return 0.0

def calc_gst(amount, rate=0.18):
    return amount * rate

def print_invoice(cart, inventory, subtotal, discount, gst, total, categories, promo_hits, timestamp):
    print("\n" + "=" * 40)
    print(f"INVOICE | {timestamp}")
    print("=" * 40)
    for code, qty in cart:
        item = inventory[code]
        print(f"{item['name']} x{qty} = Rs.{item['price'] * qty:.2f}")
    print("-" * 40)
    print(f"Categories Bought : {categories}")
    print(f"Promo Items Hit   : {promo_hits if promo_hits else 'None'}")
    print(f"Subtotal          : Rs.{subtotal:.2f}")
    print(f"Discount          : -Rs.{discount:.2f}")
    print(f"GST (18%)         : +Rs.{gst:.2f}")
    print(f"Net Payable       : Rs.{total:.2f}")
    print("=" * 40)
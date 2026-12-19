import math
from datetime import datetime
import billing_utils as bu

inventory = {
    "P101": {"name": "Notebook", "category": "Stationery", "price": 120, "stock": 20},
    "P102": {"name": "Mouse", "category": "Electronics", "price": 650, "stock": 10},
    "P103": {"name": "Bottle", "category": "Lifestyle", "price": 350, "stock": 15},
    "P104": {"name": "Keyboard", "category": "Electronics", "price": 1200, "stock": 8},
}
promo_items = {"P102", "P104"}
cart = []

print("Available Inventory:")
for code, info in inventory.items():
    print(f"{code}: {info['name']} ({info['category']}) - Rs.{info['price']} [Stock: {info['stock']}]")

while True:
    code = input("\nEnter item code (or 'done' to checkout): ").strip().upper()
    if code == "DONE":
        break
    if code not in inventory:
        print("Invalid code.")
        continue

    qty_str = input("Enter quantity: ").strip()
    if not qty_str.isdigit() or int(qty_str) <= 0:
        print("Invalid quantity.")
        continue

    qty = int(qty_str)
    if qty > inventory[code]["stock"]:
        print(f"Only {inventory[code]['stock']} left in stock.")
        continue

    inventory[code]["stock"] -= qty
    cart.append((code, qty))

if not cart:
    print("Cart is empty.")
else:
    subtotal = sum(inventory[c]["price"] * q for c, q in cart)
    purchased_codes = {c for c, _ in cart}
    purchased_categories = {inventory[c]["category"] for c, _ in cart}
    promo_hits = purchased_codes & promo_items

    discount = bu.calc_discount(subtotal)
    gst = bu.calc_gst(subtotal - discount)
    final_total = math.ceil((subtotal - discount + gst) * 100) / 100
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    bu.print_invoice(cart, inventory, subtotal, discount, gst, final_total, purchased_categories, promo_hits, ts)
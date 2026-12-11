"""A tiny shopping cart used to practise CI/CD."""


class Cart:
    def __init__(self):
        self.items = {}  # name -> {"price": float, "qty": int}

    def add_item(self, name, price, qty=1, tax=10):
        if price < 0:
            raise ValueError("price cannot be negative")
        if qty <= 0:
            raise ValueError("qty must be positive")
        if tax < 0:
            raise ValueError("tax cannot be negative")
        if name in self.items:
            self.items[name]["qty"] += qty
        else:
            self.items[name] = {"price": price, "qty": qty, "tax": tax}

    def remove_item(self, name):
        if name not in self.items:
            raise KeyError(f"{name} is not in the cart")
        del self.items[name]

    def item_count(self):
        return sum(item["qty"] for item in self.items.values())

    def subtotal(self):
        return round(sum(i["price"] * i["qty"] for i in self.items.values()), 2)

    def total_with_tax(self):
        total_amount = 0
        for i in self.items.values():
            price = i["price"] * i["qty"]
            price_with_tax = price + (price * i["tax"]/100)
            total_amount = total_amount + price_with_tax

        return round(total_amount,2)
    

"""A tiny shopping cart used to practise CI/CD."""


class Cart:
    def __init__(self):
        self.items = {}  # name -> {"price": float, "qty": int}

    def add_item(self, name, price, qty=1):
        if price < 0:
            raise ValueError("price cannot be negative")
        if qty <= 0:
            raise ValueError("qty must be positive")
        if name in self.items:
            self.items[name]["qty"] += qty
        else:
            self.items[name] = {"price": price, "qty": qty}

    def remove_item(self, name):
        if name not in self.items:
            raise KeyError(f"{name} is not in the cart")
        del self.items[name]

    def item_count(self):
        return sum(item["qty"] for item in self.items.values())

    def subtotal(self):
        return round(sum(i["price"] * i["qty"] for i in self.items.values()), 2)

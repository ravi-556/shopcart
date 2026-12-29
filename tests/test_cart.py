import pytest

from shopcart import Cart


def test_new_cart_is_empty():
    cart = Cart()
    assert cart.item_count() == 0
    assert cart.subtotal() == 0


def test_add_item():
    cart = Cart()
    cart.add_item("apple", 0.5, qty=4)
    assert cart.item_count() == 4
    assert cart.subtotal() == 2.0


def test_adding_same_item_increases_qty():
    cart = Cart()
    cart.add_item("apple", 0.5)
    cart.add_item("apple", 0.5, qty=2)
    assert cart.items["apple"]["qty"] == 3


def test_remove_item():
    cart = Cart()
    cart.add_item("apple", 0.5)
    cart.remove_item("apple")
    assert cart.item_count() == 0


def test_remove_missing_item_raises():
    with pytest.raises(KeyError):
        Cart().remove_item("banana")


def test_negative_price_rejected():
    with pytest.raises(ValueError):
        Cart().add_item("apple", -1)


def test_total_price():
    cart = Cart()
    cart.add_item("apple", 0.5, qty=4)
    cart.add_item("bananas", 1, qty=2, tax=5)
    cart.add_item("orange", 2, qty=6, tax=8)
    assert cart.total_with_tax() == 17.26

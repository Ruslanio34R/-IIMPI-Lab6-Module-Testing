import pytest
from src.inventory import Inventory, Item, OutOfStockError, UnknownItemError

@pytest.fixture
def inventory():
    inv = Inventory()
    inv.add(Item('apple', 10.0), 10)
    return inv

def test_item_default_quantity_is_zero():
    assert Item('apple', 0).quantity == 0

@pytest.mark.parametrize('name, price, quantity', [('', 10, 0), ('a', -1, 0), ('a', 1, -1)])
def test_item_invalid_fields_raise(name, price, quantity):
    with pytest.raises(ValueError):
        Item(name, price, quantity)

def test_item_valid_fields_preserved():
    item = Item('a', 2.5, 1)
    assert (item.name, item.price, item.quantity) == ('a', 2.5, 1)

def test_add_new_item_default_quantity():
    inv = Inventory()
    inv.add(Item('a', 2, 8))
    assert inv.find('a').quantity == 1

def test_add_existing_item_increases_quantity(inventory):
    inventory.add(Item('apple', 10), 2)
    assert inventory.find('apple').quantity == 12

@pytest.mark.parametrize('quantity', [0, -1])
def test_add_invalid_quantity_raises(inventory, quantity):
    with pytest.raises(ValueError):
        inventory.add(Item('a', 1), quantity)

def test_remove_partial_quantity_decreases(inventory):
    inventory.remove('apple')
    assert inventory.find('apple').quantity == 9

def test_remove_all_quantity_deletes_item(inventory):
    inventory.remove('apple', 10)
    with pytest.raises(UnknownItemError):
        inventory.find('apple')

@pytest.mark.parametrize('quantity', [0, -1])
def test_remove_invalid_quantity_raises(inventory, quantity):
    with pytest.raises(ValueError):
        inventory.remove('apple', quantity)

def test_remove_unknown_item_raises(inventory):
    with pytest.raises(UnknownItemError):
        inventory.remove('banana')

def test_remove_excess_quantity_raises(inventory):
    with pytest.raises(OutOfStockError):
        inventory.remove('apple', 11)

def test_find_existing_item_returns_item(inventory):
    assert inventory.find('apple') == Item('apple', 10, 10)

def test_find_unknown_item_raises(inventory):
    with pytest.raises(UnknownItemError):
        inventory.find('banana')

def test_total_value_empty_is_zero():
    assert Inventory().total_value() == 0

def test_total_value_multiple_items_is_sum(inventory):
    inventory.add(Item('pear', 2.346), 3)
    assert inventory.total_value() == pytest.approx(107.04)

def test_low_stock_default_threshold_sorted(inventory):
    inventory.add(Item('z', 1), 5)
    inventory.add(Item('b', 1), 1)
    inventory.add(Item('c', 1), 6)
    assert inventory.low_stock() == ['b', 'z']

def test_low_stock_explicit_threshold_includes_boundary(inventory):
    assert inventory.low_stock(10) == ['apple']

def test_low_stock_zero_returns_empty(inventory):
    assert inventory.low_stock(0) == []

def test_low_stock_negative_threshold_raises(inventory):
    with pytest.raises(ValueError):
        inventory.low_stock(-1)

@pytest.mark.parametrize('percent, expected', [(0, 100), (10, 90), (100, 0)])
def test_apply_discount_valid_percent(inventory, percent, expected):
    assert inventory.apply_discount(percent) == pytest.approx(expected)

@pytest.mark.parametrize('percent', [-1, 101])
def test_apply_discount_invalid_percent_raises(inventory, percent):
    with pytest.raises(ValueError):
        inventory.apply_discount(percent)

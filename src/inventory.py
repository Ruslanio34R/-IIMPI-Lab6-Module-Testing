"""Модуль складского учёта для лабораторной работы по модульному тестированию."""
from dataclasses import dataclass

class OutOfStockError(Exception):
    """Выбрасывается при попытке списать больше, чем есть на складе."""

class UnknownItemError(Exception):
    """Выбрасывается при обращении к отсутствующей позиции."""

@dataclass
class Item:
    name: str
    price: float
    quantity: int = 0

    def __post_init__(self):
        if not self.name:
            raise ValueError("name must not be empty")
        if self.price < 0:
            raise ValueError("price must be non-negative")
        if self.quantity < 0:
            raise ValueError("quantity must be non-negative")

class Inventory:
    def __init__(self):
        self._items: dict[str, Item] = {}

    def add(self, item: Item, quantity: int = 1) -> None:
        if quantity <= 0:
            raise ValueError("quantity must be positive")
        if item.name in self._items:
            self._items[item.name].quantity += quantity
        else:
            item.quantity = quantity
            self._items[item.name] = item

    def remove(self, name: str, quantity: int = 1) -> None:
        if quantity <= 0:
            raise ValueError("quantity must be positive")
        if name not in self._items:
            raise UnknownItemError(name)
        item = self._items[name]
        if item.quantity < quantity:
            raise OutOfStockError(f"{name}: have {item.quantity}, need {quantity}")
        item.quantity -= quantity
        if item.quantity == 0:
            del self._items[name]

    def find(self, name: str) -> Item:
        if name not in self._items:
            raise UnknownItemError(name)
        return self._items[name]

    def total_value(self) -> float:
        return round(sum(i.price * i.quantity for i in self._items.values()), 2)

    def low_stock(self, threshold: int = 5) -> list[str]:
        if threshold < 0:
            raise ValueError("threshold must be non-negative")
        return sorted(n for n, i in self._items.items() if i.quantity <= threshold)

    def apply_discount(self, percent: float) -> float:
        if not 0 <= percent <= 100:
            raise ValueError("percent must be in 0..100")
        return round(self.total_value() * (1 - percent / 100), 2)

"""Small untyped inventory utility for the testing and typing exercise."""

from typing import TypedDict


class InventoryItem(TypedDict):
    sku: str
    price: float
    quantity: int


def find_item(
    items: list[InventoryItem],
    sku: str
) -> InventoryItem | None:
    """Find an inventory item by SKU."""
    for item in items:
        if item['sku'] == sku:
            return item
    return None

def total_value(items: list[InventoryItem]) -> float:
    """Calculate the total value of all inventory items."""
    return sum(
        item['price'] * item['quantity']
        for item in items
    )

def available_items(items: list[InventoryItem]) -> list[InventoryItem]:
    """Return inventory items with a positive quantity."""
    return [item for item in items if item['quantity'] > 0]

def apply_discount(price: float, percent: float) -> float:
    """Apply a percentage discount to a price."""
    if percent < 0 or percent > 100:
        raise ValueError('discount must be between 0 and 100')
    return round(price * (1 - percent / 100), 2)

def adjust_quantity(
    items: list[InventoryItem],
    sku: str,
    delta: int
) -> InventoryItem:
    """Adjust an item's quantity and return the updated item."""
    item = find_item(items, sku)
    if item is None:
        raise KeyError(sku)
    new_quantity = item['quantity'] + delta
    if new_quantity < 0:
        raise ValueError('quantity cannot be negative')
    item['quantity'] = new_quantity
    return item

def inventory_summary(items: list[InventoryItem]) -> dict[str, int | float]:
    """Return a summary of inventory counts and total value."""
    return {
        'count': len(items),
        'available': len(available_items(items)),
        'value': total_value(items)
    }
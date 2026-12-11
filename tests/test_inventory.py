import pytest

from src.inventory import (
    InventoryItem,
    find_item,
    total_value,
    available_items,
    apply_discount,
    adjust_quantity,
    inventory_summary
)


@pytest.fixture
def sample_inventory() -> list[InventoryItem]:
    """Provide sample inventory records for testing."""
    return [
        {
            "sku": "A101",
            "price": 100.0,
            "quantity": 5
        },
        {
            "sku": "B202",
            "price": 250.0,
            "quantity": 0
        },
        {
            "sku": "C303",
            "price": 50.0,
            "quantity": 3
        }
    ]

def test_find_item_existing_sku(
    sample_inventory: list[InventoryItem]
) -> None:
    result = find_item(sample_inventory, "A101")

    assert result is not None
    assert result["sku"] == "A101"
    assert result["price"] == 100.0
    assert result is sample_inventory[0]

def test_find_item_missing_sku(
    sample_inventory: list[InventoryItem]
) -> None:
    result = find_item(sample_inventory, "Z999")

    assert result is None

def test_total_value(sample_inventory: list[InventoryItem]) -> None:
    result = total_value(sample_inventory)

    assert result == 650.0

def test_total_value_empty_inventory() -> None:
    result = total_value([])

    assert result == 0

def test_available_items(sample_inventory: list[InventoryItem]) -> None:
    result = available_items(sample_inventory)

    assert len(result) == 2
    assert [item["sku"] for item in result] == ["A101", "C303"]

def test_available_items_empty_inventory() -> None:
    result = available_items([])

    assert result == []

@pytest.mark.parametrize(
    "price, percent, expected",
    [
        (100.0, 10.0, 90.0),
        (100.0, 50.0, 50.0),
        (100.0, 0.0, 100.0),
        (100.0, 100.0, 0.0),
        (99.99, 10.0, 89.99),
    ],
)
def test_apply_discount(
    price: float,
    percent: float,
    expected: float
) -> None:
    result = apply_discount(price, percent)

    assert result == expected

@pytest.mark.parametrize(
    "price, percent",
    [
        (100.0, -5.0),
        (100.0, 110.0),
    ],
)
def test_apply_discount_invalid_percentage(
    price: float,
    percent: float
) -> None:
    with pytest.raises(ValueError, match="discount must be between 0 and 100"):
        apply_discount(price, percent)

def test_adjust_quantity_increase(
    sample_inventory: list[InventoryItem]
) -> None:
    result = adjust_quantity(sample_inventory, "A101", 3)

    assert result["quantity"] == 8
    assert sample_inventory[0]["quantity"] == 8

def test_adjust_quantity_decrease(
    sample_inventory: list[InventoryItem]
) -> None:
    result = adjust_quantity(sample_inventory, "A101", -2)

    assert result["quantity"] == 3
    assert sample_inventory[0]["quantity"] == 3

def test_adjust_quantity_negative_result(
    sample_inventory: list[InventoryItem]
) -> None:
    with pytest.raises(
        ValueError,
        match="quantity cannot be negative"
    ):
        adjust_quantity(sample_inventory, "A101", -6)

    assert sample_inventory[0]["quantity"] == 5

def test_adjust_quantity_missing_sku(
    sample_inventory: list[InventoryItem]
) -> None:
    with pytest.raises(KeyError):
        adjust_quantity(sample_inventory, "Z999", 2)

    assert sample_inventory[0]["quantity"] == 5
    
def test_inventory_summary(
    sample_inventory: list[InventoryItem]
) -> None:
    result = inventory_summary(sample_inventory)

    assert result == {
        "count": 3,
        "available": 2,
        "value": 650.0
    }

def test_inventory_summary_empty_inventory() -> None:
    result = inventory_summary([])

    assert result == {
        "count": 0,
        "available": 0,
        "value": 0
    }
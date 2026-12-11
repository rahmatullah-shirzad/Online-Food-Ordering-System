import pytest
from project import load_menu, add_to_cart, calculate_bill, save_order


def test_load_menu():
    menu = load_menu("menu.csv")
    assert "1" in menu
    assert menu["1"]["name"] == "Kabuli Pulao"
    assert menu["1"]["price"] == 8.50
    assert load_menu("missing_file.csv") == {}


def test_add_to_cart():
    menu = {
        "1": {"name": "Kabuli Pulao", "category": "Main", "price": 8.50},
        "2": {"name": "Mantu", "category": "Main", "price": 7.00},
    }
    cart = {}

    # Test adding a new item
    add_to_cart(cart, menu, "1", 2)
    assert cart == {"1": 2}

    # Test adding more of the same item
    add_to_cart(cart, menu, "1", 1)
    assert cart == {"1": 3}

    # Test invalid food ID and zero/negative quantity
    with pytest.raises(ValueError):
        add_to_cart(cart, menu, "99", 1)
    with pytest.raises(ValueError):
        add_to_cart(cart, menu, "1", 0)


def test_calculate_bill():
    menu = {
        "1": {"name": "Kabuli Pulao", "category": "Main", "price": 10.00},
        "5": {"name": "Green Tea", "category": "Drink", "price": 2.00},
    }
    cart = {"1": 2, "5": 1}  # Subtotal: 20.00 + 2.00 = 22.00

    subtotal, tax, total = calculate_bill(cart, menu, tax_rate=0.05)
    assert subtotal == 22.00
    assert tax == 1.10
    assert total == 23.10


def test_save_order(tmp_path):
    test_file = tmp_path / "test_orders.csv"
    cart = {"1": 2}

    # Test saving a valid order using a temporary file
    assert save_order("Ahmad", cart, 17.85, filename=str(test_file)) is True

    content = test_file.read_text()
    assert "Ahmad" in content
    assert "1x2" in content
    assert "17.85" in content

    # Test empty customer name raises ValueError
    with pytest.raises(ValueError):
        save_order("", cart, 17.85, filename=str(test_file))

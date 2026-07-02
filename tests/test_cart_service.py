"""Tests for cart service."""

import pytest

from src.services.cart_service import CartService
from src.services.product_service import ProductService


@pytest.fixture
def cart_setup():
    """Set up a cart with a product service containing products."""
    product_service = ProductService()
    product_service.add_product("Widget", 10.0, "WDG-001", quantity=20)
    product_service.add_product("Gadget", 25.0, "GDG-001", quantity=10)
    product_service.add_product(
        "Sale Item", 50.0, "SALE-001", quantity=5
    )
    product_service.get_product("SALE-001").apply_discount(20.0)
    cart = CartService(product_service)
    return cart, product_service


class TestAddItem:
    def test_add_item_basic(self, cart_setup):
        cart, _ = cart_setup
        assert cart.add_item("WDG-001", 2) is True
        item = cart.get_item("WDG-001")
        assert item is not None
        assert item.quantity == 2

    def test_add_item_default_quantity(self, cart_setup):
        cart, _ = cart_setup
        cart.add_item("WDG-001")
        assert cart.get_item("WDG-001").quantity == 1

    def test_add_item_increases_quantity(self, cart_setup):
        cart, _ = cart_setup
        cart.add_item("WDG-001", 2)
        cart.add_item("WDG-001", 3)
        assert cart.get_item("WDG-001").quantity == 5

    def test_add_item_zero_quantity_raises(self, cart_setup):
        cart, _ = cart_setup
        with pytest.raises(ValueError, match="Quantity must be positive"):
            cart.add_item("WDG-001", 0)

    def test_add_item_negative_quantity_raises(self, cart_setup):
        cart, _ = cart_setup
        with pytest.raises(ValueError, match="Quantity must be positive"):
            cart.add_item("WDG-001", -1)

    def test_add_nonexistent_product_raises(self, cart_setup):
        cart, _ = cart_setup
        with pytest.raises(ValueError, match="Product not found"):
            cart.add_item("NONE-001")

    def test_add_out_of_stock_raises(self, cart_setup):
        cart, product_service = cart_setup
        product_service.add_product("Empty", 5.0, "EMPTY-001", quantity=0)
        with pytest.raises(ValueError, match="out of stock"):
            cart.add_item("EMPTY-001")

    def test_add_exceeds_stock_raises(self, cart_setup):
        cart, _ = cart_setup
        with pytest.raises(ValueError, match="Not enough stock"):
            cart.add_item("GDG-001", 50)

    def test_add_incremental_exceeds_stock_raises(self, cart_setup):
        cart, _ = cart_setup
        cart.add_item("GDG-001", 8)
        with pytest.raises(ValueError, match="Not enough stock"):
            cart.add_item("GDG-001", 5)


class TestRemoveItem:
    def test_remove_existing_item(self, cart_setup):
        cart, _ = cart_setup
        cart.add_item("WDG-001", 2)
        assert cart.remove_item("WDG-001") is True
        assert cart.get_item("WDG-001") is None

    def test_remove_nonexistent_item(self, cart_setup):
        cart, _ = cart_setup
        assert cart.remove_item("WDG-001") is False


class TestUpdateQuantity:
    def test_update_quantity(self, cart_setup):
        cart, _ = cart_setup
        cart.add_item("WDG-001", 2)
        assert cart.update_quantity("WDG-001", 5) is True
        assert cart.get_item("WDG-001").quantity == 5

    def test_update_quantity_to_zero_removes(self, cart_setup):
        cart, _ = cart_setup
        cart.add_item("WDG-001", 2)
        cart.update_quantity("WDG-001", 0)
        assert cart.get_item("WDG-001") is None

    def test_update_quantity_negative_removes(self, cart_setup):
        cart, _ = cart_setup
        cart.add_item("WDG-001", 2)
        cart.update_quantity("WDG-001", -1)
        assert cart.get_item("WDG-001") is None

    def test_update_quantity_not_in_cart_raises(self, cart_setup):
        cart, _ = cart_setup
        with pytest.raises(ValueError, match="Item not in cart"):
            cart.update_quantity("WDG-001", 5)

    def test_update_quantity_exceeds_stock_raises(self, cart_setup):
        cart, _ = cart_setup
        cart.add_item("GDG-001", 2)
        with pytest.raises(ValueError, match="Not enough stock"):
            cart.update_quantity("GDG-001", 50)


class TestCartCalculations:
    def test_get_total_single_item(self, cart_setup):
        cart, _ = cart_setup
        cart.add_item("WDG-001", 3)
        assert cart.get_total() == 30.0

    def test_get_total_multiple_items(self, cart_setup):
        cart, _ = cart_setup
        cart.add_item("WDG-001", 2)
        cart.add_item("GDG-001", 1)
        assert cart.get_total() == 45.0

    def test_get_total_with_discounted_item(self, cart_setup):
        cart, _ = cart_setup
        cart.add_item("SALE-001", 1)
        assert cart.get_total() == 40.0  # 50 * 0.8 = 40

    def test_get_total_empty_cart(self, cart_setup):
        cart, _ = cart_setup
        assert cart.get_total() == 0.0

    def test_subtotal_calculation(self, cart_setup):
        cart, _ = cart_setup
        cart.add_item("SALE-001", 2)
        item = cart.get_item("SALE-001")
        assert item.subtotal == 80.0  # 50 * 0.8 * 2


class TestCartState:
    def test_get_item_count(self, cart_setup):
        cart, _ = cart_setup
        cart.add_item("WDG-001", 3)
        cart.add_item("GDG-001", 2)
        assert cart.get_item_count() == 2

    def test_get_total_quantity(self, cart_setup):
        cart, _ = cart_setup
        cart.add_item("WDG-001", 3)
        cart.add_item("GDG-001", 2)
        assert cart.get_total_quantity() == 5

    def test_is_empty_true(self, cart_setup):
        cart, _ = cart_setup
        assert cart.is_empty() is True

    def test_is_empty_false(self, cart_setup):
        cart, _ = cart_setup
        cart.add_item("WDG-001")
        assert cart.is_empty() is False

    def test_clear_cart(self, cart_setup):
        cart, _ = cart_setup
        cart.add_item("WDG-001", 2)
        cart.add_item("GDG-001", 1)
        cart.clear()
        assert cart.is_empty() is True
        assert cart.get_item_count() == 0

    def test_get_items(self, cart_setup):
        cart, _ = cart_setup
        cart.add_item("WDG-001", 2)
        cart.add_item("GDG-001", 1)
        items = cart.get_items()
        assert len(items) == 2


class TestApplyCoupon:
    def test_apply_coupon(self, cart_setup):
        cart, _ = cart_setup
        cart.add_item("WDG-001", 10)
        total_after = cart.apply_coupon(10.0)
        assert total_after == 90.0  # 100 - 10% = 90

    def test_apply_coupon_zero(self, cart_setup):
        cart, _ = cart_setup
        cart.add_item("WDG-001", 5)
        assert cart.apply_coupon(0.0) == 50.0

    def test_apply_coupon_full(self, cart_setup):
        cart, _ = cart_setup
        cart.add_item("WDG-001", 5)
        assert cart.apply_coupon(100.0) == 0.0

    def test_apply_coupon_invalid_raises(self, cart_setup):
        cart, _ = cart_setup
        with pytest.raises(ValueError, match="Discount must be between 0 and 100"):
            cart.apply_coupon(150.0)

    def test_apply_coupon_negative_raises(self, cart_setup):
        cart, _ = cart_setup
        with pytest.raises(ValueError, match="Discount must be between 0 and 100"):
            cart.apply_coupon(-10.0)

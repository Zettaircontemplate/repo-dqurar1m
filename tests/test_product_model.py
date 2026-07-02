"""Tests for product model."""

import pytest

from src.models.product import Product


class TestProductCreation:
    def test_create_basic_product(self):
        product = Product(name="Widget", price=9.99, sku="WDG-001")
        assert product.name == "Widget"
        assert product.price == 9.99
        assert product.sku == "WDG-001"
        assert product.quantity == 0
        assert product.category == "general"
        assert product.is_available is True
        assert product.discount_percent == 0.0
        assert product.tags == []

    def test_create_product_with_all_fields(self):
        product = Product(
            name="Gadget",
            price=29.99,
            sku="GDG-001",
            description="A great gadget",
            quantity=50,
            category="electronics",
            discount_percent=10.0,
            tags=["sale", "new"],
        )
        assert product.description == "A great gadget"
        assert product.quantity == 50
        assert product.category == "electronics"
        assert product.discount_percent == 10.0
        assert product.tags == ["sale", "new"]

    def test_negative_price_raises(self):
        with pytest.raises(ValueError, match="Price cannot be negative"):
            Product(name="Bad", price=-1.0, sku="BAD-001")

    def test_negative_quantity_raises(self):
        with pytest.raises(ValueError, match="Quantity cannot be negative"):
            Product(name="Bad", price=10.0, sku="BAD-001", quantity=-1)

    def test_invalid_discount_raises(self):
        with pytest.raises(ValueError, match="Discount must be between 0 and 100"):
            Product(name="Bad", price=10.0, sku="BAD-001", discount_percent=150)


class TestProductProperties:
    def test_discounted_price_no_discount(self):
        product = Product(name="Widget", price=100.0, sku="WDG-001")
        assert product.discounted_price == 100.0

    def test_discounted_price_with_discount(self):
        product = Product(
            name="Widget", price=100.0, sku="WDG-001", discount_percent=25.0
        )
        assert product.discounted_price == 75.0

    def test_is_in_stock_true(self):
        product = Product(name="Widget", price=10.0, sku="WDG-001", quantity=5)
        assert product.is_in_stock is True

    def test_is_in_stock_false_no_quantity(self):
        product = Product(name="Widget", price=10.0, sku="WDG-001", quantity=0)
        assert product.is_in_stock is False

    def test_is_in_stock_false_unavailable(self):
        product = Product(
            name="Widget", price=10.0, sku="WDG-001", quantity=5, is_available=False
        )
        assert product.is_in_stock is False


class TestProductMethods:
    def test_apply_discount(self):
        product = Product(name="Widget", price=100.0, sku="WDG-001")
        product.apply_discount(20.0)
        assert product.discount_percent == 20.0
        assert product.discounted_price == 80.0

    def test_apply_discount_invalid(self):
        product = Product(name="Widget", price=100.0, sku="WDG-001")
        with pytest.raises(ValueError):
            product.apply_discount(150.0)

    def test_update_quantity_add(self):
        product = Product(name="Widget", price=10.0, sku="WDG-001", quantity=5)
        product.update_quantity(3)
        assert product.quantity == 8

    def test_update_quantity_remove(self):
        product = Product(name="Widget", price=10.0, sku="WDG-001", quantity=5)
        product.update_quantity(-3)
        assert product.quantity == 2

    def test_update_quantity_below_zero_raises(self):
        product = Product(name="Widget", price=10.0, sku="WDG-001", quantity=2)
        with pytest.raises(ValueError, match="Cannot reduce quantity below zero"):
            product.update_quantity(-5)

    def test_add_tag(self):
        product = Product(name="Widget", price=10.0, sku="WDG-001")
        product.add_tag("sale")
        assert "sale" in product.tags

    def test_add_duplicate_tag(self):
        product = Product(name="Widget", price=10.0, sku="WDG-001", tags=["sale"])
        product.add_tag("sale")
        assert product.tags.count("sale") == 1

    def test_add_empty_tag(self):
        product = Product(name="Widget", price=10.0, sku="WDG-001")
        product.add_tag("")
        assert product.tags == []

    def test_remove_tag(self):
        product = Product(name="Widget", price=10.0, sku="WDG-001", tags=["sale"])
        product.remove_tag("sale")
        assert "sale" not in product.tags

    def test_remove_nonexistent_tag(self):
        product = Product(name="Widget", price=10.0, sku="WDG-001")
        product.remove_tag("nonexistent")
        assert product.tags == []


class TestProductSerialization:
    def test_to_dict(self):
        product = Product(
            name="Widget", price=100.0, sku="WDG-001", quantity=10, discount_percent=10
        )
        data = product.to_dict()
        assert data["name"] == "Widget"
        assert data["price"] == 100.0
        assert data["sku"] == "WDG-001"
        assert data["quantity"] == 10
        assert data["discounted_price"] == 90.0
        assert data["is_in_stock"] is True

    def test_from_dict(self):
        data = {
            "name": "Widget",
            "price": 50.0,
            "sku": "WDG-002",
            "description": "A widget",
            "quantity": 20,
            "category": "tools",
            "discount_percent": 5.0,
            "tags": ["featured"],
        }
        product = Product.from_dict(data)
        assert product.name == "Widget"
        assert product.price == 50.0
        assert product.sku == "WDG-002"
        assert product.quantity == 20
        assert product.tags == ["featured"]

    def test_from_dict_minimal(self):
        data = {"name": "Widget", "price": 10.0, "sku": "WDG-003"}
        product = Product.from_dict(data)
        assert product.name == "Widget"
        assert product.quantity == 0
        assert product.category == "general"

    def test_from_dict_missing_name(self):
        with pytest.raises(ValueError, match="Missing required field: name"):
            Product.from_dict({"price": 10.0, "sku": "WDG-001"})

    def test_from_dict_missing_price(self):
        with pytest.raises(ValueError, match="Missing required field: price"):
            Product.from_dict({"name": "Widget", "sku": "WDG-001"})

    def test_from_dict_missing_sku(self):
        with pytest.raises(ValueError, match="Missing required field: sku"):
            Product.from_dict({"name": "Widget", "price": 10.0})

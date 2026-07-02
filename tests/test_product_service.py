"""Tests for product service."""

import pytest

from src.services.product_service import ProductService


class TestAddProduct:
    def test_add_basic_product(self):
        service = ProductService()
        product = service.add_product("Widget", 9.99, "WDG-001")
        assert product.name == "Widget"
        assert product.price == 9.99
        assert product.sku == "WDG-001"

    def test_add_product_with_all_fields(self):
        service = ProductService()
        product = service.add_product(
            "Gadget", 29.99, "GDG-001", "A gadget", 10, "electronics"
        )
        assert product.description == "A gadget"
        assert product.quantity == 10
        assert product.category == "electronics"

    def test_add_duplicate_sku_raises(self):
        service = ProductService()
        service.add_product("Widget", 9.99, "WDG-001")
        with pytest.raises(ValueError, match="SKU already exists"):
            service.add_product("Another", 19.99, "WDG-001")

    def test_add_product_negative_price_raises(self):
        service = ProductService()
        with pytest.raises(ValueError, match="Price cannot be negative"):
            service.add_product("Bad", -5.0, "BAD-001")


class TestGetProduct:
    def test_get_existing_product(self):
        service = ProductService()
        service.add_product("Widget", 9.99, "WDG-001")
        product = service.get_product("WDG-001")
        assert product is not None
        assert product.name == "Widget"

    def test_get_nonexistent_product(self):
        service = ProductService()
        assert service.get_product("NONE") is None


class TestRemoveProduct:
    def test_remove_existing_product(self):
        service = ProductService()
        service.add_product("Widget", 9.99, "WDG-001")
        assert service.remove_product("WDG-001") is True
        assert service.get_product("WDG-001") is None

    def test_remove_nonexistent_product(self):
        service = ProductService()
        assert service.remove_product("NONE") is False


class TestUpdatePrice:
    def test_update_price_success(self):
        service = ProductService()
        service.add_product("Widget", 9.99, "WDG-001")
        assert service.update_price("WDG-001", 14.99) is True
        assert service.get_product("WDG-001").price == 14.99

    def test_update_price_nonexistent(self):
        service = ProductService()
        with pytest.raises(ValueError, match="Product not found"):
            service.update_price("NONE", 10.0)

    def test_update_price_negative_raises(self):
        service = ProductService()
        service.add_product("Widget", 9.99, "WDG-001")
        with pytest.raises(ValueError, match="Price cannot be negative"):
            service.update_price("WDG-001", -1.0)


class TestUpdateStock:
    def test_update_stock_add(self):
        service = ProductService()
        service.add_product("Widget", 9.99, "WDG-001", quantity=5)
        assert service.update_stock("WDG-001", 10) is True
        assert service.get_product("WDG-001").quantity == 15

    def test_update_stock_remove(self):
        service = ProductService()
        service.add_product("Widget", 9.99, "WDG-001", quantity=10)
        assert service.update_stock("WDG-001", -3) is True
        assert service.get_product("WDG-001").quantity == 7

    def test_update_stock_nonexistent(self):
        service = ProductService()
        with pytest.raises(ValueError, match="Product not found"):
            service.update_stock("NONE", 5)

    def test_update_stock_below_zero_raises(self):
        service = ProductService()
        service.add_product("Widget", 9.99, "WDG-001", quantity=2)
        with pytest.raises(ValueError):
            service.update_stock("WDG-001", -5)


class TestApplyDiscount:
    def test_apply_discount_success(self):
        service = ProductService()
        service.add_product("Widget", 100.0, "WDG-001")
        assert service.apply_discount("WDG-001", 20.0) is True
        assert service.get_product("WDG-001").discounted_price == 80.0

    def test_apply_discount_nonexistent(self):
        service = ProductService()
        with pytest.raises(ValueError, match="Product not found"):
            service.apply_discount("NONE", 10.0)


class TestListProducts:
    def test_list_all(self):
        service = ProductService()
        service.add_product("Widget", 9.99, "WDG-001", quantity=5)
        service.add_product("Gadget", 19.99, "GDG-001", quantity=0)
        products = service.list_products()
        assert len(products) == 2

    def test_list_by_category(self):
        service = ProductService()
        service.add_product("Widget", 9.99, "WDG-001", category="tools")
        service.add_product("Gadget", 19.99, "GDG-001", category="electronics")
        products = service.list_products(category="tools")
        assert len(products) == 1
        assert products[0].name == "Widget"

    def test_list_in_stock_only(self):
        service = ProductService()
        service.add_product("Widget", 9.99, "WDG-001", quantity=5)
        service.add_product("Gadget", 19.99, "GDG-001", quantity=0)
        products = service.list_products(in_stock_only=True)
        assert len(products) == 1
        assert products[0].name == "Widget"


class TestSearchProducts:
    def test_search_by_name(self):
        service = ProductService()
        service.add_product("Blue Widget", 9.99, "WDG-001")
        service.add_product("Red Gadget", 19.99, "GDG-001")
        results = service.search_products("widget")
        assert len(results) == 1
        assert results[0].name == "Blue Widget"

    def test_search_by_description(self):
        service = ProductService()
        service.add_product("Widget", 9.99, "WDG-001", description="A blue item")
        results = service.search_products("blue")
        assert len(results) == 1

    def test_search_empty_query(self):
        service = ProductService()
        service.add_product("Widget", 9.99, "WDG-001")
        assert service.search_products("") == []


class TestPriceRange:
    def test_get_products_by_price_range(self):
        service = ProductService()
        service.add_product("Cheap", 5.0, "CH-001")
        service.add_product("Medium", 50.0, "MD-001")
        service.add_product("Expensive", 500.0, "EX-001")
        results = service.get_products_by_price_range(10.0, 100.0)
        assert len(results) == 1
        assert results[0].name == "Medium"


class TestInventoryValue:
    def test_total_inventory_value(self):
        service = ProductService()
        service.add_product("Widget", 10.0, "WDG-001", quantity=5)
        service.add_product("Gadget", 20.0, "GDG-001", quantity=3)
        assert service.get_total_inventory_value() == 110.0

    def test_empty_inventory_value(self):
        service = ProductService()
        assert service.get_total_inventory_value() == 0.0


class TestProductCount:
    def test_product_count(self):
        service = ProductService()
        service.add_product("Widget", 9.99, "WDG-001")
        service.add_product("Gadget", 19.99, "GDG-001")
        assert service.get_product_count() == 2

    def test_empty_count(self):
        service = ProductService()
        assert service.get_product_count() == 0

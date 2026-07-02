"""Product service for managing product operations."""

from typing import Optional

from src.models.product import Product


class ProductService:
    """Service for product catalog operations."""

    def __init__(self):
        self._products: dict[str, Product] = {}

    def add_product(
        self,
        name: str,
        price: float,
        sku: str,
        description: str = "",
        quantity: int = 0,
        category: str = "general",
    ) -> Product:
        """Add a new product to the catalog."""
        if sku in self._products:
            raise ValueError(f"Product with SKU already exists: {sku}")
        if price < 0:
            raise ValueError("Price cannot be negative")

        product = Product(
            name=name,
            price=price,
            sku=sku,
            description=description,
            quantity=quantity,
            category=category,
        )
        self._products[sku] = product
        return product

    def get_product(self, sku: str) -> Optional[Product]:
        """Get a product by SKU."""
        return self._products.get(sku)

    def remove_product(self, sku: str) -> bool:
        """Remove a product from the catalog."""
        if sku in self._products:
            del self._products[sku]
            return True
        return False

    def update_price(self, sku: str, new_price: float) -> bool:
        """Update a product's price."""
        product = self.get_product(sku)
        if not product:
            raise ValueError(f"Product not found: {sku}")
        if new_price < 0:
            raise ValueError("Price cannot be negative")
        product.price = new_price
        return True

    def update_stock(self, sku: str, quantity_change: int) -> bool:
        """Update a product's stock quantity."""
        product = self.get_product(sku)
        if not product:
            raise ValueError(f"Product not found: {sku}")
        product.update_quantity(quantity_change)
        return True

    def apply_discount(self, sku: str, discount_percent: float) -> bool:
        """Apply a discount to a product."""
        product = self.get_product(sku)
        if not product:
            raise ValueError(f"Product not found: {sku}")
        product.apply_discount(discount_percent)
        return True

    def list_products(
        self, category: Optional[str] = None, in_stock_only: bool = False
    ) -> list[Product]:
        """List products with optional filters."""
        products = list(self._products.values())
        if category:
            products = [p for p in products if p.category == category]
        if in_stock_only:
            products = [p for p in products if p.is_in_stock]
        return products

    def search_products(self, query: str) -> list[Product]:
        """Search products by name or description."""
        if not query:
            return []
        query_lower = query.lower()
        return [
            product
            for product in self._products.values()
            if query_lower in product.name.lower()
            or query_lower in product.description.lower()
        ]

    def get_products_by_price_range(
        self, min_price: float = 0, max_price: float = float("inf")
    ) -> list[Product]:
        """Get products within a price range."""
        return [
            product
            for product in self._products.values()
            if min_price <= product.price <= max_price
        ]

    def get_total_inventory_value(self) -> float:
        """Calculate total value of all inventory."""
        return sum(
            product.price * product.quantity for product in self._products.values()
        )

    def get_product_count(self) -> int:
        """Get total number of products."""
        return len(self._products)

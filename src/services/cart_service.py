"""Shopping cart service."""

from dataclasses import dataclass, field
from typing import Optional

from src.models.product import Product
from src.services.product_service import ProductService


@dataclass
class CartItem:
    """Represents an item in the shopping cart."""

    product: Product
    quantity: int

    @property
    def subtotal(self) -> float:
        """Calculate subtotal for this cart item."""
        return round(self.product.discounted_price * self.quantity, 2)


class CartService:
    """Service for shopping cart operations."""

    def __init__(self, product_service: ProductService):
        self._product_service = product_service
        self._items: dict[str, CartItem] = {}

    def add_item(self, sku: str, quantity: int = 1) -> bool:
        """Add an item to the cart."""
        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        product = self._product_service.get_product(sku)
        if not product:
            raise ValueError(f"Product not found: {sku}")
        if not product.is_in_stock:
            raise ValueError(f"Product is out of stock: {sku}")

        if sku in self._items:
            new_qty = self._items[sku].quantity + quantity
            if new_qty > product.quantity:
                raise ValueError("Not enough stock available")
            self._items[sku].quantity = new_qty
        else:
            if quantity > product.quantity:
                raise ValueError("Not enough stock available")
            self._items[sku] = CartItem(product=product, quantity=quantity)

        return True

    def remove_item(self, sku: str) -> bool:
        """Remove an item from the cart entirely."""
        if sku in self._items:
            del self._items[sku]
            return True
        return False

    def update_quantity(self, sku: str, quantity: int) -> bool:
        """Update the quantity of an item in the cart."""
        if quantity <= 0:
            return self.remove_item(sku)

        if sku not in self._items:
            raise ValueError(f"Item not in cart: {sku}")

        product = self._product_service.get_product(sku)
        if not product:
            raise ValueError(f"Product no longer exists in catalog: {sku}")
        if quantity > product.quantity:
            raise ValueError("Not enough stock available")

        self._items[sku].quantity = quantity
        return True

    def get_item(self, sku: str) -> Optional[CartItem]:
        """Get a specific item from the cart."""
        return self._items.get(sku)

    def get_items(self) -> list[CartItem]:
        """Get all items in the cart."""
        return list(self._items.values())

    def get_total(self) -> float:
        """Calculate the total price of all items in the cart."""
        return round(sum(item.subtotal for item in self._items.values()), 2)

    def get_item_count(self) -> int:
        """Get the total number of distinct items in the cart."""
        return len(self._items)

    def get_total_quantity(self) -> int:
        """Get the total quantity of all items in the cart."""
        return sum(item.quantity for item in self._items.values())

    def clear(self) -> None:
        """Remove all items from the cart."""
        self._items.clear()

    def is_empty(self) -> bool:
        """Check if the cart is empty."""
        return len(self._items) == 0

    def apply_coupon(self, discount_percent: float) -> float:
        """Apply a coupon discount to the cart total."""
        if not 0 <= discount_percent <= 100:
            raise ValueError("Discount must be between 0 and 100")
        total = self.get_total()
        discount = round(total * discount_percent / 100, 2)
        return round(total - discount, 2)

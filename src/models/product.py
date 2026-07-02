"""Product model module."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class Product:
    """Represents a product in the catalog."""

    name: str
    price: float
    sku: str
    description: str = ""
    quantity: int = 0
    category: str = "general"
    created_at: datetime = field(default_factory=datetime.now)
    is_available: bool = True
    discount_percent: float = 0.0
    tags: list = field(default_factory=list)

    def __post_init__(self):
        if not self.name or not isinstance(self.name, str):
            raise ValueError("Product name must be a non-empty string")
        if not self.sku or not isinstance(self.sku, str):
            raise ValueError("SKU must be a non-empty string")
        if self.price < 0:
            raise ValueError("Price cannot be negative")
        if self.quantity < 0:
            raise ValueError("Quantity cannot be negative")
        if not 0 <= self.discount_percent <= 100:
            raise ValueError("Discount must be between 0 and 100")

    @property
    def discounted_price(self) -> float:
        """Calculate the price after discount."""
        return round(self.price * (1 - self.discount_percent / 100), 2)

    @property
    def is_in_stock(self) -> bool:
        """Check if the product is in stock."""
        return self.quantity > 0 and self.is_available

    def apply_discount(self, percent: float) -> None:
        """Apply a discount percentage to the product."""
        if not 0 <= percent <= 100:
            raise ValueError("Discount must be between 0 and 100")
        self.discount_percent = percent

    def update_quantity(self, amount: int) -> None:
        """Update the product quantity. Positive adds, negative removes."""
        new_quantity = self.quantity + amount
        if new_quantity < 0:
            raise ValueError("Cannot reduce quantity below zero")
        self.quantity = new_quantity

    def add_tag(self, tag: str) -> None:
        """Add a tag to the product."""
        if tag and tag not in self.tags:
            self.tags.append(tag)

    def remove_tag(self, tag: str) -> None:
        """Remove a tag from the product."""
        if tag in self.tags:
            self.tags.remove(tag)

    def to_dict(self) -> dict:
        """Convert product to dictionary representation."""
        return {
            "name": self.name,
            "price": self.price,
            "sku": self.sku,
            "description": self.description,
            "quantity": self.quantity,
            "category": self.category,
            "created_at": self.created_at.isoformat(),
            "is_available": self.is_available,
            "discount_percent": self.discount_percent,
            "discounted_price": self.discounted_price,
            "is_in_stock": self.is_in_stock,
            "tags": self.tags,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Product":
        """Create a Product from a dictionary."""
        for key in ("name", "price", "sku"):
            if key not in data:
                raise ValueError(f"Missing required field: {key}")
        return cls(
            name=data["name"],
            price=data["price"],
            sku=data["sku"],
            description=data.get("description", ""),
            quantity=data.get("quantity", 0),
            category=data.get("category", "general"),
            is_available=data.get("is_available", True),
            discount_percent=data.get("discount_percent", 0.0),
            tags=data.get("tags", []),
        )

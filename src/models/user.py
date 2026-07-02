"""User model module."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class User:
    """Represents a user in the system."""

    username: str
    email: str
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: Optional[datetime] = None
    is_active: bool = True
    role: str = "user"

    def deactivate(self) -> None:
        """Deactivate the user account."""
        self.is_active = False
        self.updated_at = datetime.now()

    def activate(self) -> None:
        """Activate the user account."""
        self.is_active = True
        self.updated_at = datetime.now()

    def promote(self, role: str) -> None:
        """Promote user to a new role."""
        valid_roles = ["user", "moderator", "admin"]
        if role not in valid_roles:
            raise ValueError(f"Invalid role: {role}. Must be one of {valid_roles}")
        self.role = role
        self.updated_at = datetime.now()

    def to_dict(self) -> dict:
        """Convert user to dictionary representation."""
        return {
            "username": self.username,
            "email": self.email,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "is_active": self.is_active,
            "role": self.role,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "User":
        """Create a User from a dictionary."""
        return cls(
            username=data["username"],
            email=data["email"],
            created_at=datetime.fromisoformat(data["created_at"]),
            updated_at=(
                datetime.fromisoformat(data["updated_at"])
                if data.get("updated_at")
                else None
            ),
            is_active=data.get("is_active", True),
            role=data.get("role", "user"),
        )

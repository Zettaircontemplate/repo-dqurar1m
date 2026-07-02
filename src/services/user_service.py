"""User service for managing user operations."""

from typing import Optional

from src.models.user import User
from src.utils.validators import validate_email, validate_username


class UserService:
    """Service for user CRUD operations."""

    def __init__(self):
        self._users: dict[str, User] = {}

    VALID_ROLES = ("user", "moderator", "admin")

    def create_user(self, username: str, email: str, role: str = "user") -> User:
        """Create a new user."""
        if not validate_username(username):
            raise ValueError(f"Invalid username: {username}")
        if not validate_email(email):
            raise ValueError(f"Invalid email: {email}")
        if role not in self.VALID_ROLES:
            raise ValueError(
                f"Invalid role: {role}. Must be one of {list(self.VALID_ROLES)}"
            )
        if username in self._users:
            raise ValueError(f"Username already exists: {username}")

        user = User(username=username, email=email, role=role)
        self._users[username] = user
        return user

    def get_user(self, username: str) -> Optional[User]:
        """Get a user by username."""
        return self._users.get(username)

    def delete_user(self, username: str) -> bool:
        """Delete a user by username."""
        if username in self._users:
            del self._users[username]
            return True
        return False

    def list_users(self, active_only: bool = False) -> list[User]:
        """List all users, optionally filtering by active status."""
        users = list(self._users.values())
        if active_only:
            users = [u for u in users if u.is_active]
        return users

    def deactivate_user(self, username: str) -> bool:
        """Deactivate a user account."""
        user = self.get_user(username)
        if not user:
            raise ValueError(f"User not found: {username}")
        user.deactivate()
        return True

    def activate_user(self, username: str) -> bool:
        """Activate a user account."""
        user = self.get_user(username)
        if not user:
            raise ValueError(f"User not found: {username}")
        user.activate()
        return True

    def promote_user(self, username: str, role: str) -> bool:
        """Promote a user to a new role."""
        user = self.get_user(username)
        if not user:
            raise ValueError(f"User not found: {username}")
        user.promote(role)
        return True

    def search_users(self, query: str) -> list[User]:
        """Search users by username or email."""
        if not query:
            return []
        query_lower = query.lower()
        return [
            user
            for user in self._users.values()
            if query_lower in user.username.lower()
            or query_lower in user.email.lower()
        ]

    def get_user_count(self) -> int:
        """Get total number of users."""
        return len(self._users)

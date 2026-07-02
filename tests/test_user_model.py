"""Tests for user model."""

from src.models.user import User


class TestUser:
    def test_create_user(self):
        user = User(username="testuser", email="test@example.com")
        assert user.username == "testuser"
        assert user.email == "test@example.com"
        assert user.is_active is True
        assert user.role == "user"

    def test_deactivate(self):
        user = User(username="testuser", email="test@example.com")
        user.deactivate()
        assert user.is_active is False

    def test_to_dict(self):
        user = User(username="testuser", email="test@example.com")
        data = user.to_dict()
        assert data["username"] == "testuser"
        assert data["email"] == "test@example.com"

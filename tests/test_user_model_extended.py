"""Extended tests for user model - covering remaining uncovered methods."""

import pytest

from src.models.user import User


class TestUserExtended:
    def test_activate(self):
        user = User(username="testuser", email="test@example.com", is_active=False)
        user.activate()
        assert user.is_active is True
        assert user.updated_at is not None

    def test_promote_to_admin(self):
        user = User(username="testuser", email="test@example.com")
        user.promote("admin")
        assert user.role == "admin"
        assert user.updated_at is not None

    def test_promote_to_moderator(self):
        user = User(username="testuser", email="test@example.com")
        user.promote("moderator")
        assert user.role == "moderator"

    def test_promote_invalid_role(self):
        user = User(username="testuser", email="test@example.com")
        with pytest.raises(ValueError, match="Invalid role"):
            user.promote("superadmin")

    def test_from_dict(self):
        data = {
            "username": "testuser",
            "email": "test@example.com",
            "created_at": "2024-01-01T00:00:00",
            "updated_at": "2024-06-01T12:00:00",
            "is_active": True,
            "role": "admin",
        }
        user = User.from_dict(data)
        assert user.username == "testuser"
        assert user.role == "admin"
        assert user.updated_at is not None

    def test_from_dict_minimal(self):
        data = {
            "username": "testuser",
            "email": "test@example.com",
            "created_at": "2024-01-01T00:00:00",
        }
        user = User.from_dict(data)
        assert user.username == "testuser"
        assert user.updated_at is None
        assert user.is_active is True
        assert user.role == "user"

    def test_from_dict_missing_username(self):
        with pytest.raises(ValueError, match="Missing required field: username"):
            User.from_dict(
                {"email": "test@example.com", "created_at": "2024-01-01T00:00:00"}
            )

    def test_from_dict_missing_email(self):
        with pytest.raises(ValueError, match="Missing required field: email"):
            User.from_dict(
                {"username": "testuser", "created_at": "2024-01-01T00:00:00"}
            )

    def test_from_dict_missing_created_at(self):
        with pytest.raises(ValueError, match="Missing required field: created_at"):
            User.from_dict({"username": "testuser", "email": "test@example.com"})

    def test_from_dict_invalid_created_at(self):
        with pytest.raises(ValueError, match="Invalid created_at format"):
            User.from_dict(
                {
                    "username": "testuser",
                    "email": "test@example.com",
                    "created_at": "not-a-date",
                }
            )

    def test_from_dict_invalid_updated_at(self):
        with pytest.raises(ValueError, match="Invalid updated_at format"):
            User.from_dict(
                {
                    "username": "testuser",
                    "email": "test@example.com",
                    "created_at": "2024-01-01T00:00:00",
                    "updated_at": "not-a-date",
                }
            )

"""Tests for user service."""

import pytest

from src.services.user_service import UserService


class TestUserService:
    def test_create_user(self):
        service = UserService()
        user = service.create_user("testuser", "test@example.com")
        assert user.username == "testuser"

    def test_create_user_invalid_email(self):
        service = UserService()
        with pytest.raises(ValueError):
            service.create_user("testuser", "invalid")

    def test_get_user(self):
        service = UserService()
        service.create_user("testuser", "test@example.com")
        user = service.get_user("testuser")
        assert user is not None
        assert user.username == "testuser"

    def test_get_nonexistent_user(self):
        service = UserService()
        assert service.get_user("nobody") is None

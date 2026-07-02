"""Extended tests for user service - covering remaining uncovered methods."""

import pytest

from src.services.user_service import UserService


class TestUserServiceExtended:
    def test_create_user_invalid_username(self):
        service = UserService()
        with pytest.raises(ValueError, match="Invalid username"):
            service.create_user("ab", "test@example.com")

    def test_create_duplicate_user(self):
        service = UserService()
        service.create_user("testuser", "test@example.com")
        with pytest.raises(ValueError, match="already exists"):
            service.create_user("testuser", "other@example.com")

    def test_delete_user(self):
        service = UserService()
        service.create_user("testuser", "test@example.com")
        assert service.delete_user("testuser") is True
        assert service.get_user("testuser") is None

    def test_delete_nonexistent_user(self):
        service = UserService()
        assert service.delete_user("nobody") is False

    def test_list_users(self):
        service = UserService()
        service.create_user("user1", "u1@example.com")
        service.create_user("user2", "u2@example.com")
        users = service.list_users()
        assert len(users) == 2

    def test_list_users_active_only(self):
        service = UserService()
        service.create_user("user1", "u1@example.com")
        service.create_user("user2", "u2@example.com")
        service.deactivate_user("user2")
        active = service.list_users(active_only=True)
        assert len(active) == 1
        assert active[0].username == "user1"

    def test_deactivate_user(self):
        service = UserService()
        service.create_user("testuser", "test@example.com")
        assert service.deactivate_user("testuser") is True
        user = service.get_user("testuser")
        assert user.is_active is False

    def test_deactivate_nonexistent_user(self):
        service = UserService()
        with pytest.raises(ValueError, match="User not found"):
            service.deactivate_user("nobody")

    def test_activate_user(self):
        service = UserService()
        service.create_user("testuser", "test@example.com")
        service.deactivate_user("testuser")
        assert service.activate_user("testuser") is True
        user = service.get_user("testuser")
        assert user.is_active is True

    def test_activate_nonexistent_user(self):
        service = UserService()
        with pytest.raises(ValueError, match="User not found"):
            service.activate_user("nobody")

    def test_promote_user(self):
        service = UserService()
        service.create_user("testuser", "test@example.com")
        assert service.promote_user("testuser", "admin") is True
        user = service.get_user("testuser")
        assert user.role == "admin"

    def test_promote_nonexistent_user(self):
        service = UserService()
        with pytest.raises(ValueError, match="User not found"):
            service.promote_user("nobody", "admin")

    def test_search_users_by_username(self):
        service = UserService()
        service.create_user("johndoe", "john@example.com")
        service.create_user("janedoe", "jane@example.com")
        results = service.search_users("john")
        assert len(results) == 1
        assert results[0].username == "johndoe"

    def test_search_users_by_email(self):
        service = UserService()
        service.create_user("johndoe", "john@example.com")
        results = service.search_users("example.com")
        assert len(results) == 1

    def test_search_users_empty_query(self):
        service = UserService()
        service.create_user("johndoe", "john@example.com")
        assert service.search_users("") == []

    def test_get_user_count(self):
        service = UserService()
        assert service.get_user_count() == 0
        service.create_user("user1", "u1@example.com")
        assert service.get_user_count() == 1
        service.create_user("user2", "u2@example.com")
        assert service.get_user_count() == 2

"""Tests for User model."""

from django.contrib.auth import get_user_model
from django.db.utils import IntegrityError

import pytest

from tests.factories import AdminUserFactory, UserFactory

User = get_user_model()


@pytest.mark.django_db
class TestUserModel:
    """Tests for User model."""

    def test_create_user(self):
        """Test creating a regular user."""
        user = User.objects.create_user(
            email="test@example.com",
            password="testpass123",
            first_name="Test",
            last_name="User",
        )
        assert user.email == "test@example.com"
        assert user.first_name == "Test"
        assert user.last_name == "User"
        assert user.is_active is True
        assert user.is_staff is False
        assert user.is_superuser is False
        assert user.check_password("testpass123")

    def test_create_user_without_email_fails(self):
        """Test that creating user without email raises ValueError."""
        with pytest.raises(ValueError, match="The Email field must be set"):
            User.objects.create_user(email="", password="testpass123")

    def test_create_superuser(self):
        """Test creating a superuser."""
        admin = User.objects.create_superuser(
            email="admin@example.com",
            password="adminpass123",
        )
        assert admin.is_staff is True
        assert admin.is_superuser is True
        assert admin.is_active is True

    def test_email_is_unique(self):
        """Test that email must be unique."""
        User.objects.create_user(email="test@example.com", password="pass123")

        with pytest.raises(IntegrityError):
            User.objects.create_user(email="test@example.com", password="pass456")

    def test_user_string_representation(self):
        """Test user __str__ method."""
        user = UserFactory(email="test@example.com")
        assert str(user) == "test@example.com"

    def test_get_full_name(self):
        """Test get_full_name method."""
        user = UserFactory(first_name="John", last_name="Doe")
        assert user.get_full_name() == "John Doe"

    def test_get_full_name_without_names(self):
        """Test get_full_name when no names are set."""
        user = UserFactory(first_name="", last_name="", email="test@example.com")
        assert user.get_full_name() == "test@example.com"

    def test_get_short_name(self):
        """Test get_short_name method."""
        user = UserFactory(first_name="John", email="john@example.com")
        assert user.get_short_name() == "John"

    def test_get_short_name_without_first_name(self):
        """Test get_short_name when first_name is empty."""
        user = UserFactory(first_name="", email="test@example.com")
        assert user.get_short_name() == "test@example.com"

    def test_user_factory(self):
        """Test UserFactory creates users correctly."""
        user = UserFactory()
        assert user.id is not None
        assert "@example.com" in user.email
        assert user.check_password("defaultpass123")

    def test_admin_user_factory(self):
        """Test AdminUserFactory creates admin users."""
        admin = AdminUserFactory()
        assert admin.is_staff is True
        assert admin.is_superuser is True
        assert admin.is_verified is True

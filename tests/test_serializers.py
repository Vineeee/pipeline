"""Tests for User serializers."""

from django.contrib.auth import get_user_model

import pytest

from apps.users.serializers import (
    UserCreateSerializer,
    UserSerializer,
    UserUpdateSerializer,
)

User = get_user_model()


@pytest.mark.django_db
class TestUserSerializer:
    """Tests for UserSerializer."""

    def test_user_serializer_fields(self, user):
        """Test that serializer contains expected fields."""
        serializer = UserSerializer(user)
        data = serializer.data

        assert "id" in data
        assert "email" in data
        assert "first_name" in data
        assert "last_name" in data
        assert "is_active" in data
        assert "is_verified" in data
        assert "created_at" in data
        assert "updated_at" in data
        assert "password" not in data

    def test_user_serializer_data(self, user):
        """Test that serializer returns correct data."""
        serializer = UserSerializer(user)
        data = serializer.data

        assert data["email"] == user.email
        assert data["first_name"] == user.first_name
        assert data["last_name"] == user.last_name


@pytest.mark.django_db
class TestUserCreateSerializer:
    """Tests for UserCreateSerializer."""

    def test_create_user_with_valid_data(self):
        """Test creating user with valid data."""
        data = {
            "email": "newuser@example.com",
            "password": "securepass123",
            "password_confirm": "securepass123",
            "first_name": "New",
            "last_name": "User",
        }
        serializer = UserCreateSerializer(data=data)

        assert serializer.is_valid()
        user = serializer.save()

        assert user.email == data["email"]
        assert user.check_password(data["password"])
        assert user.first_name == data["first_name"]

    def test_create_user_password_mismatch(self):
        """Test that passwords must match."""
        data = {
            "email": "test@example.com",
            "password": "password123",
            "password_confirm": "different456",
            "first_name": "Test",
            "last_name": "User",
        }
        serializer = UserCreateSerializer(data=data)

        assert not serializer.is_valid()
        assert "password" in serializer.errors

    def test_create_user_short_password(self):
        """Test that password must be at least 8 characters."""
        data = {
            "email": "test@example.com",
            "password": "short",
            "password_confirm": "short",
        }
        serializer = UserCreateSerializer(data=data)

        assert not serializer.is_valid()
        assert "password" in serializer.errors

    def test_password_not_in_representation(self):
        """Test that password is not included in serialized data."""
        data = {
            "email": "test@example.com",
            "password": "securepass123",
            "password_confirm": "securepass123",
        }
        serializer = UserCreateSerializer(data=data)
        serializer.is_valid()
        user = serializer.save()

        output = UserSerializer(user).data
        assert "password" not in output


@pytest.mark.django_db
class TestUserUpdateSerializer:
    """Tests for UserUpdateSerializer."""

    def test_update_user_fields(self, user):
        """Test updating user fields."""
        data = {"first_name": "Updated", "last_name": "Name"}
        serializer = UserUpdateSerializer(user, data=data)

        assert serializer.is_valid()
        updated_user = serializer.save()

        assert updated_user.first_name == "Updated"
        assert updated_user.last_name == "Name"

    def test_partial_update(self, user):
        """Test partial update of user."""
        original_last_name = user.last_name
        data = {"first_name": "NewFirst"}
        serializer = UserUpdateSerializer(user, data=data, partial=True)

        assert serializer.is_valid()
        updated_user = serializer.save()

        assert updated_user.first_name == "NewFirst"
        assert updated_user.last_name == original_last_name

"""Tests for User API endpoints."""

from django.contrib.auth import get_user_model
from django.urls import reverse

import pytest
from rest_framework import status

from tests.factories import UserFactory

User = get_user_model()


@pytest.mark.django_db
class TestUserRegistration:
    """Tests for user registration endpoint."""

    def test_user_registration_success(self, api_client, user_data):
        """Test successful user registration."""
        url = reverse("user-list")
        response = api_client.post(url, user_data, format="json")

        assert response.status_code == status.HTTP_201_CREATED
        assert response.data["email"] == user_data["email"]
        assert response.data["first_name"] == user_data["first_name"]
        assert "password" not in response.data
        assert User.objects.filter(email=user_data["email"]).exists()

    def test_user_registration_password_mismatch(self, api_client, user_data):
        """Test registration fails when passwords don't match."""
        url = reverse("user-list")
        user_data["password_confirm"] = "differentpassword"
        response = api_client.post(url, user_data, format="json")

        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert "password" in response.data

    def test_user_registration_invalid_email(self, api_client, user_data):
        """Test registration fails with invalid email."""
        url = reverse("user-list")
        user_data["email"] = "not-an-email"
        response = api_client.post(url, user_data, format="json")

        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert "email" in response.data

    def test_user_registration_duplicate_email(self, api_client, user_data):
        """Test registration fails with duplicate email."""
        UserFactory(email=user_data["email"])
        url = reverse("user-list")
        response = api_client.post(url, user_data, format="json")

        assert response.status_code == status.HTTP_400_BAD_REQUEST

    def test_user_registration_short_password(self, api_client, user_data):
        """Test registration fails with short password."""
        url = reverse("user-list")
        user_data["password"] = "short"
        user_data["password_confirm"] = "short"
        response = api_client.post(url, user_data, format="json")

        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert "password" in response.data


@pytest.mark.django_db
class TestUserList:
    """Tests for user list endpoint."""

    def test_user_list_requires_authentication(self, api_client):
        """Test that listing users requires authentication."""
        url = reverse("user-list")
        response = api_client.get(url)

        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_user_list_authenticated(self, authenticated_client):
        """Test listing users when authenticated."""
        UserFactory.create_batch(5)
        url = reverse("user-list")
        response = authenticated_client.get(url)

        assert response.status_code == status.HTTP_200_OK
        assert len(response.data["results"]) >= 5


@pytest.mark.django_db
class TestUserDetail:
    """Tests for user detail endpoint."""

    def test_user_detail_requires_authentication(self, api_client, user):
        """Test that user detail requires authentication."""
        url = reverse("user-detail", kwargs={"pk": user.pk})
        response = api_client.get(url)

        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_user_detail_authenticated(self, authenticated_client, user):
        """Test retrieving user detail when authenticated."""
        url = reverse("user-detail", kwargs={"pk": user.pk})
        response = authenticated_client.get(url)

        assert response.status_code == status.HTTP_200_OK
        assert response.data["email"] == user.email
        assert response.data["id"] == user.id


@pytest.mark.django_db
class TestUserMe:
    """Tests for /me endpoint."""

    def test_me_endpoint_requires_authentication(self, api_client):
        """Test that /me endpoint requires authentication."""
        url = reverse("user-me")
        response = api_client.get(url)

        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_me_endpoint_returns_current_user(self, authenticated_client, user):
        """Test that /me returns current authenticated user."""
        url = reverse("user-me")
        response = authenticated_client.get(url)

        assert response.status_code == status.HTTP_200_OK
        assert response.data["email"] == user.email
        assert response.data["id"] == user.id


@pytest.mark.django_db
class TestUserUpdate:
    """Tests for user update endpoints."""

    def test_update_me_endpoint(self, authenticated_client, user):
        """Test updating current user via /update_me endpoint."""
        url = reverse("user-update-me")
        data = {"first_name": "Updated", "last_name": "Name"}
        response = authenticated_client.put(url, data, format="json")

        assert response.status_code == status.HTTP_200_OK
        assert response.data["first_name"] == "Updated"
        assert response.data["last_name"] == "Name"

        user.refresh_from_db()
        assert user.first_name == "Updated"
        assert user.last_name == "Name"

    def test_partial_update_me_endpoint(self, authenticated_client, user):
        """Test partial update of current user."""
        url = reverse("user-update-me")
        data = {"first_name": "NewFirst"}
        response = authenticated_client.patch(url, data, format="json")

        assert response.status_code == status.HTTP_200_OK
        assert response.data["first_name"] == "NewFirst"

        user.refresh_from_db()
        assert user.first_name == "NewFirst"

    def test_update_user_requires_authentication(self, api_client, user):
        """Test that updating user requires authentication."""
        url = reverse("user-detail", kwargs={"pk": user.pk})
        data = {"first_name": "Updated"}
        response = api_client.put(url, data, format="json")

        assert response.status_code == status.HTTP_401_UNAUTHORIZED

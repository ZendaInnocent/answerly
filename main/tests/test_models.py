import pytest
from django.contrib.auth.models import User


@pytest.mark.django_db
def test_user():
    users = User.objects.all()
    assert users.count != 0

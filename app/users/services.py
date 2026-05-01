from django.db import IntegrityError
from rest_framework.exceptions import ValidationError

from .models import User

def register_user(email, name, password):
    try:
        return User.objects.create_user(
            email=email,
            name=name,
            password=password
        )
    except IntegrityError:
        raise ValidationError({
            "email": "Email already exists"
        })
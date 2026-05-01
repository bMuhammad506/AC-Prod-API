from .models import User

def register_user(email, name, password):
    user = User.objects.create_user(
        email=email,
        name=name,
        password=password
    )
    return user
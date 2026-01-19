import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sem6.settings')
django.setup()

from django.contrib.auth.models import User
from tour_and_travalling.models import ragister

# Create a test user
username = "testuser"
email = "test@example.com"
password = "test123"

# Check if user already exists
if User.objects.filter(username=username).exists():
    print(f"User '{username}' already exists!")
    user = User.objects.get(username=username)
    # Update password
    user.set_password(password)
    user.save()
    print(f"Password updated for user '{username}'")
else:
    # Create new user
    user = User.objects.create_user(username=username, email=email, password=password)
    user.save()
    print(f"✓ User created successfully!")
    print(f"  Username: {username}")
    print(f"  Email: {email}")
    print(f"  Password: {password}")

# Also create entry in ragister model
if not ragister.objects.filter(email_id=email).exists():
    reg = ragister(
        name=username,
        email_id=email,
        password=password,
        conpassword=password
    )
    reg.save()
    print(f"✓ Registration record created!")

print("\n" + "="*50)
print("TEST USER CREDENTIALS:")
print("="*50)
print(f"Username: {username}")
print(f"Password: {password}")
print("="*50)

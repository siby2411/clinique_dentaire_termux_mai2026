import os
import django
from django.contrib.auth.hashers import make_password

# Install django-crispy-forms
os.system('pip install django-crispy-forms')

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'clinique_dentaire.settings')

# Create a superuser with the specified credentials
from django.contrib.auth import get_user_model

User = get_user_model()

# Hash the password
password = make_password('admin123')

# Create or update the admin user
admin_user, created = User.objects.get_or_create(
    username='admin',
    defaults={
        'password': password,
        'is_superuser': True,
        'is_staff': True,
        'is_active': True,
        'email': 'admin@example.com',
        'first_name': 'Admin',
        'last_name': 'User',
        'role': 'admin',
        'phone': '1234567890',
        'adresse': 'Admin Address'
    }
)

if not created:
    admin_user.password = password
    admin_user.save()

print("Admin user created or updated successfully.")

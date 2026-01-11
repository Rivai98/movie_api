import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'movie_api.settings')
django.setup()

from django.contrib.auth import get_user_model
User = get_user_model()

USERNAME = 'admin'
EMAIL = 'admin@example.com'
PASSWORD = 'adminpass123'

if not User.objects.filter(username=USERNAME).exists():
    User.objects.create_superuser(USERNAME, EMAIL, PASSWORD)
    print('Superuser created:', USERNAME)
else:
    print('Superuser already exists:', USERNAME)

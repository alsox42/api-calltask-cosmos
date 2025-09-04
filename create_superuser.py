import os
import django
from django.contrib.auth import get_user_model

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'calltasks.settings')
django.setup()

User = get_user_model()

try:
    User.objects.create_superuser(
        username='admin',
        email='admin@example.com',
        password='a10l12s14o',
        nome='Administrador',
        tipo='admin'
    )
    print('Superusuário criado com sucesso!')
except Exception as e:
    print(f'Erro ao criar superusuário: {e}') 
import os
from .base import *

SECRET_KEY = 'django-insecure-weza+$n5p8qgdg!$brb$o@!(1e^(9r^0&hc&*!2i96ki667msn'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = os.getenv('DEBUG', 'True') == 'True'

ALLOWED_HOSTS = ['*']

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
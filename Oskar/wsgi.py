"""
WSGI config for Oskar project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/
"""
import os
import sys

path = '/home/Fresko/Taplink'
if path not in sys.path:
    sys.path.append(path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'Oskar.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
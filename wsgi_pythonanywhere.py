import os
import sys

# Add your project directory to the sys.path
path = '/home/YOUR_USERNAME/Tour-Travel-main'
if path not in sys.path:
    sys.path.insert(0, path)

# Set environment variable to tell Django where your settings module is
os.environ['DJANGO_SETTINGS_MODULE'] = 'sem6.settings'

# Import Django's WSGI handler
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()

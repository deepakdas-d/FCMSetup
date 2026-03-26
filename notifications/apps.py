# notifications/apps.py

from django.apps import AppConfig

class NotificationsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'notifications'

    def ready(self):
        print("[DEBUG] AppConfig ready() called")   # 👈 ADD THIS
        import notifications.firebase
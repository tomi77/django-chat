import django

if django.VERSION < (3, 2):
    # Django >= 3.2 detects the single AppConfig automatically
    # (default_app_config is deprecated in 3.2 and removed in 4.1).
    default_app_config = 'chat.apps.ChatConfig'

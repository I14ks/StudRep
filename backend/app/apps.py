
from django.apps import AppConfig
from django.db.models.signals import post_migrate



class ApiConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'app'

    def ready(self):
        from app.migration_helpers import generate_application_forms
        post_migrate.connect(generate_application_forms, sender=self.__class__)
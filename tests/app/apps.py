"""Django app configuration for tests.app."""

from django.apps import AppConfig


class TestsAppConfig(AppConfig):
    """Configuration for the tests app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "tests.app"
    verbose_name = "Tests App"

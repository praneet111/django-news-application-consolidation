from django.apps import AppConfig


class NewsAppConfig(AppConfig):
    """
    News application configuration.
    """

    default_auto_field = 'django.db.models.BigAutoField'
    name = 'news_app'

    def ready(self):
        """
        Load signals.
        """

        from . import signals  # noqa: F401
     
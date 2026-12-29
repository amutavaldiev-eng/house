from django.apps import AppConfig


class HouseConfig(AppConfig):
    name = 'house'
    def ready(self):
        import house.signals
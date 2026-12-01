from django.apps import AppConfig
from data_wizard.sources.apps import SourcesConfig


class KodtjänstConfig(AppConfig):
    default = True
    name = 'kodtjanst'
    default_auto_field = 'django.db.models.AutoField'


class DataWizardSourcesConfig(SourcesConfig):
    default_auto_field = 'django.db.models.AutoField'

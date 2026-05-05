from django.contrib import admin
from django.apps import apps

# Enregistrement automatique de tous les modèles
for model in apps.get_app_config('core').get_models():
    try:
        admin.site.register(model)
    except:
        pass

admin.site.site_header = "Clinique Dentaire OMEGA"
admin.site.site_title = "Clinique Dentaire"
admin.site.index_title = "Administration"

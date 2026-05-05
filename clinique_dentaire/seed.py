import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'clinique_dentaire.settings')
django.setup()

from core.models import Patient, Dentiste, RendezVous, Facture
from django.utils import timezone

# Patient
p = Patient.objects.create(nom="Diallo", prenom="Mamadou", telephone="770000000")

# Dentiste
d = Dentiste.objects.create(nom="Dr Ndiaye", specialite="Orthodontie")

# Rendez-vous
rdv = RendezVous.objects.create(
    patient=p,
    dentiste=d,
    date=timezone.now().date(),
    heure_debut="10:00",
    heure_fin="11:00",
    statut="En attente"
)

# Facture
Facture.objects.create(
    patient=p,
    numero_facture="F001",
    total_ht=10000,
    tva=1800,
    total_ttc=11800,
    date_emission=timezone.now().date()
)

print("✅ Données insérées avec succès")

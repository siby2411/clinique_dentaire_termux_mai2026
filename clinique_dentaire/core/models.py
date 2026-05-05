from django.db import models
from django.contrib.auth.models import AbstractUser
import datetime

class User(AbstractUser):
    EST_DENTISTE = 'dentiste'
    EST_SECRETAIRE = 'secretaire'
    EST_ADMIN = 'admin'
    EST_PATIENT = 'patient'
    
    ROLE_CHOICES = [
        (EST_DENTISTE, 'Dentiste'),
        (EST_SECRETAIRE, 'Secrétaire'),
        (EST_ADMIN, 'Administrateur'),
        (EST_PATIENT, 'Patient'),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=EST_PATIENT)
    phone = models.CharField(max_length=20, blank=True)
    adresse = models.TextField(blank=True)

    # FIXED: related_name uniques
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='custom_users',
        blank=True,
        help_text='Les groupes.',
        verbose_name="groupes",
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='custom_users_permissions',
        blank=True,
        help_text='Permissions spécifiques.',
        verbose_name="permissions utilisateur",
    )

    class Meta:
        verbose_name = 'Utilisateur'
        verbose_name_plural = 'Utilisateurs'

class Patient(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='patient_profile')
    code_patient = models.CharField(max_length=20, unique=True, editable=False)
    date_naissance = models.DateField()
    groupe_sanguin = models.CharField(max_length=5, blank=True)
    allergies = models.TextField(blank=True)
    antecedent_medicaux = models.TextField(blank=True)
    date_creation = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.code_patient:
            last = Patient.objects.order_by('id').last()
            new_num = (last.code_patient.split('-')[-1] if last else '0001')
            self.code_patient = f"PAT-{datetime.datetime.now().year}-{int(new_num)+1:04d}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user.get_full_name()} - {self.code_patient}"

class Dentiste(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='dentiste_profile')
    code_dentiste = models.CharField(max_length=20, unique=True, editable=False)
    specialite = models.CharField(max_length=100)
    numero_ordre = models.CharField(max_length=50, blank=True)
    date_embauche = models.DateField(auto_now_add=True)
    actif = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        if not self.code_dentiste:
            last = Dentiste.objects.order_by('id').last()
            new_num = (last.code_dentiste.split('-')[-1] if last else '0001')
            self.code_dentiste = f"DOC-{datetime.datetime.now().year}-{int(new_num)+1:04d}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Dr. {self.user.last_name} - {self.code_dentiste}"

class Presence(models.Model):
    dentiste = models.ForeignKey(Dentiste, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    heure_arrivee = models.TimeField()
    heure_depart = models.TimeField(null=True, blank=True)
    present = models.BooleanField(default=True)

class RendezVous(models.Model):
    STATUT_CHOICES = [
        ('programme', 'Programmé'), ('confirme', 'Confirmé'),
        ('annule', 'Annulé'), ('termine', 'Terminé'),
    ]
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    dentiste = models.ForeignKey(Dentiste, on_delete=models.CASCADE)
    date = models.DateField()
    heure_debut = models.TimeField()
    heure_fin = models.TimeField()
    motif = models.CharField(max_length=255)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='programme')
    notes = models.TextField(blank=True)
    cree_le = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"RDV {self.patient} - {self.date}"

class Soin(models.Model):
    rendezvous = models.ForeignKey(RendezVous, on_delete=models.CASCADE)
    description = models.CharField(max_length=255)
    montant = models.DecimalField(max_digits=10, decimal_places=2)
    dents_concernees = models.CharField(max_length=50, blank=True)
    acte = models.CharField(max_length=100)
    effectue_le = models.DateTimeField(auto_now_add=True)

class Facture(models.Model):
    numero_facture = models.CharField(max_length=20, unique=True, editable=False)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    rendezvous = models.ForeignKey(RendezVous, on_delete=models.SET_NULL, null=True, blank=True)
    date_emission = models.DateField(auto_now_add=True)
    total_ht = models.DecimalField(max_digits=10, decimal_places=2)
    tva = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_ttc = models.DecimalField(max_digits=10, decimal_places=2)
    reglee = models.BooleanField(default=False)

    def save(self, *args, **kwargs):
        if not self.numero_facture:
            last_num = Facture.objects.order_by('id').last()
            new_num = int(last_num.numero_facture.split('-')[-1])+1 if last_num else 1
            self.numero_facture = f"FAC-{datetime.datetime.now().year}-{new_num:04d}"
        self.total_ttc = self.total_ht + self.tva
        super().save(*args, **kwargs)

class Paiement(models.Model):
    MODE_CHOICES = [('especes', 'Espèces'), ('carte', 'Carte'), ('cheque', 'Chèque'), ('virement', 'Virement')]
    facture = models.ForeignKey(Facture, on_delete=models.CASCADE)
    montant = models.DecimalField(max_digits=10, decimal_places=2)
    mode = models.CharField(max_length=20, choices=MODE_CHOICES)
    date_paiement = models.DateField(auto_now_add=True)
    reference = models.CharField(max_length=100, blank=True)

class Radiographie(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    titre = models.CharField(max_length=200)
    fichier = models.ImageField(upload_to='radiographies/')
    date_upload = models.DateTimeField(auto_now_add=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.titre} - {self.patient.code_patient}"

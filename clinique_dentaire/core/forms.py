from django import forms
from .models import *

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = '__all__'

class DentisteForm(forms.ModelForm):
    class Meta:
        model = Dentiste
        fields = '__all__'

class RendezVousForm(forms.ModelForm):
    class Meta:
        model = RendezVous
        fields = '__all__'

class FactureForm(forms.ModelForm):
    class Meta:
        model = Facture
        fields = '__all__'

class PaiementForm(forms.ModelForm):
    class Meta:
        model = Paiement
        fields = '__all__'

class SoinForm(forms.ModelForm):
    class Meta:
        model = Soin
        fields = '__all__'

class RadiographieForm(forms.ModelForm):
    class Meta:
        model = Radiographie
        fields = '__all__'

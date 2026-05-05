#!/bin/bash
# fix_clinique_complete.sh

cd /root/clinique_dentaire
source venv/bin/activate

echo "=== CORRECTION COMPLÈTE clinique_dentaire ==="

# 1. Créer un views.py complet avec toutes les fonctions nécessaires
cat > core/views.py << 'EOF'
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.apps import apps
from django.http import HttpResponse

# Récupérer les modèles
Patient = apps.get_model('core', 'Patient')
RendezVous = apps.get_model('core', 'RendezVous')
Radiographie = apps.get_model('core', 'Radiographie')
Dentiste = apps.get_model('core', 'Dentiste')
Facture = apps.get_model('core', 'Facture')
Soin = apps.get_model('core', 'Soin')

from .forms import RadiographieForm, RechercheForm, PatientForm, RendezVousForm

# Vue dashboard (accueil)
def dashboard(request):
    context = {
        'patients_count': Patient.objects.count() if Patient else 0,
        'rdv_count': RendezVous.objects.count() if RendezVous else 0,
        'radiographies_count': Radiographie.objects.count() if Radiographie else 0,
    }
    return render(request, 'core/dashboard.html', context)

# Index (alias de dashboard)
def index(request):
    return dashboard(request)

# Vues patients
@login_required
def patient_list(request):
    patients = Patient.objects.all().order_by('-id') if Patient else []
    return render(request, 'core/patient_list.html', {'patients': patients})

@login_required
def patient_detail(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    rendezvous = RendezVous.objects.filter(patient=patient) if RendezVous else []
    radiographies = Radiographie.objects.filter(patient=patient) if Radiographie else []
    return render(request, 'core/patient_detail.html', {
        'patient': patient,
        'rendezvous': rendezvous,
        'radiographies': radiographies,
    })

@login_required
def patient_create(request):
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Patient créé avec succès')
            return redirect('patient_list')
    else:
        form = PatientForm()
    return render(request, 'core/patient_form.html', {'form': form})

@login_required
def patient_edit(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == 'POST':
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            messages.success(request, 'Patient modifié avec succès')
            return redirect('patient_detail', pk=pk)
    else:
        form = PatientForm(instance=patient)
    return render(request, 'core/patient_form.html', {'form': form, 'patient': patient})

# Vues rendez-vous
@login_required
def rendezvous_list(request):
    rendezvous = RendezVous.objects.all().order_by('-date_rdv') if RendezVous else []
    return render(request, 'core/rendezvous_list.html', {'rendezvous': rendezvous})

@login_required
def rendezvous_create(request):
    if request.method == 'POST':
        form = RendezVousForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Rendez-vous créé')
            return redirect('rendezvous_list')
    else:
        form = RendezVousForm()
    return render(request, 'core/rendezvous_form.html', {'form': form})

# Vues radiographie
@login_required
def radiographie_list(request):
    radiographies = Radiographie.objects.all().order_by('-date_upload') if Radiographie else []
    return render(request, 'core/radiographie_list.html', {'radiographies': radiographies})

@login_required
def radiographie_create(request):
    if request.method == 'POST':
        form = RadiographieForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Radiographie ajoutée')
            return redirect('radiographie_list')
    else:
        form = RadiographieForm()
    return render(request, 'core/radiographie_form.html', {'form': form})

@login_required
def radiographie_detail(request, pk):
    radiographie = get_object_or_404(Radiographie, pk=pk)
    return render(request, 'core/radiographie_detail.html', {'radiographie': radiographie})

# Recherche
def search(request):
    form = RechercheForm(request.GET)
    results = []
    if form.is_valid() and Patient:
        query = form.cleaned_data.get('query')
        if query:
            results = Patient.objects.filter(nom__icontains=query) | Patient.objects.filter(prenom__icontains=query)
    return render(request, 'core/search.html', {'form': form, 'results': results})
EOF

echo "✅ views.py créé"

# 2. Créer le fichier urls.py
cat > core/urls.py << 'EOF'
from django.urls import path
from . import views

urlpatterns = [
    # Dashboard
    path('', views.dashboard, name='dashboard'),
    path('index/', views.index, name='index'),
    
    # Patients
    path('patients/', views.patient_list, name='patient_list'),
    path('patients/<int:pk>/', views.patient_detail, name='patient_detail'),
    path('patients/create/', views.patient_create, name='patient_create'),
    path('patients/<int:pk>/edit/', views.patient_edit, name='patient_edit'),
    
    # Rendez-vous
    path('rendezvous/', views.rendezvous_list, name='rendezvous_list'),
    path('rendezvous/create/', views.rendezvous_create, name='rendezvous_create'),
    
    # Radiographies
    path('radiographies/', views.radiographie_list, name='radiographie_list'),
    path('radiographies/create/', views.radiographie_create, name='radiographie_create'),
    path('radiographies/<int:pk>/', views.radiographie_detail, name='radiographie_detail'),
    
    # Recherche
    path('search/', views.search, name='search'),
]
EOF

echo "✅ urls.py créé"

# 3. Mettre à jour forms.py avec les bons champs
cat > core/forms.py << 'EOF'
from django import forms
from django.apps import apps

Radiographie = apps.get_model('core', 'Radiographie')
Patient = apps.get_model('core', 'Patient')
RendezVous = apps.get_model('core', 'RendezVous')

class RadiographieForm(forms.ModelForm):
    class Meta:
        model = Radiographie
        fields = ['patient', 'titre', 'fichier', 'description']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

class RechercheForm(forms.Form):
    query = forms.CharField(label='Rechercher', max_length=100, required=False)

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = '__all__'
        widgets = {
            'date_naissance': forms.DateInput(attrs={'type': 'date'}),
        }

class RendezVousForm(forms.ModelForm):
    class Meta:
        model = RendezVous
        fields = '__all__'
        widgets = {
            'date_rdv': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }
EOF

echo "✅ forms.py mis à jour"

# 4. Admin minimal
cat > core/admin.py << 'EOF'
from django.contrib import admin
from django.apps import apps

for model in apps.get_app_config('core').get_models():
    try:
        admin.site.register(model)
    except:
        pass
EOF

echo "✅ admin.py mis à jour"

# 5. Tester
echo ""
echo "=== TEST ==="
python3 manage.py check

echo ""
echo "✅ Correction terminée"

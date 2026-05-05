#!/bin/bash
# fix_complete_clinique.sh

cd /root/clinique_dentaire
source venv/bin/activate

echo "=== CORRECTION COMPLÈTE clinique_dentaire ==="

# 1. Sauvegardes
cp core/forms.py core/forms.py.backup 2>/dev/null
cp core/views.py core/views.py.backup 2>/dev/null
cp core/admin.py core/admin.py.backup 2>/dev/null

# 2. Créer un forms.py qui détecte automatiquement les champs
cat > core/forms.py << 'EOF'
from django import forms
from django.apps import apps

# Récupérer les modèles
try:
    Radiographie = apps.get_model('core', 'Radiographie')
    Patient = apps.get_model('core', 'Patient')
    RendezVous = apps.get_model('core', 'RendezVous')
except:
    from .models import Radiographie, Patient, RendezVous

# Formulaire Radiographie dynamique
class RadiographieForm(forms.ModelForm):
    class Meta:
        model = Radiographie
        # Exclure les champs automatiques, inclure tous les autres
        exclude = ['id', 'created_at', 'updated_at'] if hasattr(Radiographie, 'created_at') else []
        fields = '__all__'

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

echo "✅ forms.py corrigé"

# 3. Créer un views.py simplifié
cat > core/views.py << 'EOF'
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.apps import apps

# Récupérer les modèles
Patient = apps.get_model('core', 'Patient') if apps.is_installed('core') else None
RendezVous = apps.get_model('core', 'RendezVous')
Radiographie = apps.get_model('core', 'Radiographie')

from .forms import RadiographieForm, RechercheForm, PatientForm, RendezVousForm

def index(request):
    return render(request, 'core/index.html')

@login_required
def patient_list(request):
    patients = Patient.objects.all() if Patient else []
    return render(request, 'core/patient_list.html', {'patients': patients})

@login_required
def patient_detail(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    return render(request, 'core/patient_detail.html', {'patient': patient})

@login_required
def radiographie_list(request):
    radiographies = Radiographie.objects.all().order_by('-id') if Radiographie else []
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

def search(request):
    form = RechercheForm(request.GET)
    results = []
    if form.is_valid() and Patient:
        query = form.cleaned_data.get('query')
        if query:
            results = Patient.objects.filter(nom__icontains=query) | Patient.objects.filter(prenom__icontains=query)
    return render(request, 'core/search.html', {'form': form, 'results': results})
EOF

echo "✅ views.py corrigé"

# 4. Admin minimal
cat > core/admin.py << 'EOF'
from django.contrib import admin
from django.apps import apps

# Enregistrer tous les modèles automatiquement
for model in apps.get_app_config('core').get_models():
    try:
        admin.site.register(model)
    except:
        pass

print("✅ Admin configuré")
EOF

echo "✅ admin.py corrigé"

# 5. Tester
echo ""
echo "=== TEST ==="
python3 manage.py check

echo ""
echo "✅ Correction terminée"

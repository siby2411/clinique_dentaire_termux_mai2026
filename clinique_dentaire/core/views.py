from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.apps import apps
from django.db.models import Sum
from django.utils import timezone

from .forms import PatientForm, FactureForm

Patient = apps.get_model('core', 'Patient')
Dentiste = apps.get_model('core', 'Dentiste')
RendezVous = apps.get_model('core', 'RendezVous')
Facture = apps.get_model('core', 'Facture')
Paiement = apps.get_model('core', 'Paiement')
Soin = apps.get_model('core', 'Soin')
Presence = apps.get_model('core', 'Presence')
Radiographie = apps.get_model('core', 'Radiographie')


# =========================
# DASHBOARD
# =========================
@login_required
def dashboard(request):
    context = {
        'total_patients': Patient.objects.count(),
        'total_dentistes': Dentiste.objects.count(),
        'total_rdv': RendezVous.objects.count(),
        'ca_total': Facture.objects.aggregate(Sum('total_ttc'))['total_ttc__sum'] or 0,
    }
    return render(request, 'core/dashboard.html', context)


# =========================
# PATIENTS
# =========================
@login_required
def patient_list(request):
    return render(request, 'core/patient_list.html',
                  {'patients': Patient.objects.all().order_by('-id')})


@login_required
def patient_create(request):
    form = PatientForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('patient_list')
    return render(request, 'core/patient_form.html', {'form': form})


@login_required
def patient_detail(request, pk):
    return render(request, 'core/patient_detail.html',
                  {'patient': get_object_or_404(Patient, pk=pk)})


# =========================
# DENTISTES
# =========================
@login_required
def dentiste_list(request):
    return render(request, 'core/dentiste_list.html',
                  {'dentistes': Dentiste.objects.all()})


# =========================
# RENDEZ-VOUS
# =========================
@login_required
def rendezvous_list(request):
    return render(request, 'core/rendezvous_list.html',
                  {'rendezvous': RendezVous.objects.all().order_by('-id')})


# =========================
# FACTURES
# =========================
@login_required
def facture_list(request):
    factures = Facture.objects.all()
    total = factures.aggregate(Sum('total_ttc'))['total_ttc__sum'] or 0
    return render(request, 'core/facture_list.html',
                  {'factures': factures, 'total': total})


@login_required
def facture_create(request):
    form = FactureForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('facture_list')
    return render(request, 'core/facture_form.html', {'form': form})


# =========================
# PAIEMENTS
# =========================
@login_required
def paiement_list(request):
    return render(request, 'core/paiement_list.html',
                  {'paiements': Paiement.objects.all()})


# =========================
# SOINS
# =========================
@login_required
def soin_list(request):
    return render(request, 'core/soin_list.html',
                  {'soins': Soin.objects.all()})


# =========================
# PRESENCE
# =========================
@login_required
def presence_list(request):
    return render(request, 'core/presence_list.html',
                  {'presences': Presence.objects.all()})


# =========================
# RADIOGRAPHIE
# =========================
@login_required
def radiographie_list(request):
    return render(request, 'core/radiographie_list.html',
                  {'radiographies': Radiographie.objects.all()})


# =========================
# STATISTIQUES (IMPORTANT)
# =========================
@login_required
def statistiques(request):
    return render(request, 'core/statistiques.html', {
        'total_patients': Patient.objects.count(),
        'total_factures': Facture.objects.count(),
        'ca_total': Facture.objects.aggregate(Sum('total_ttc'))['total_ttc__sum'] or 0,
    })


# =========================
# RAPPORTS
# =========================
@login_required
def rapports_financiers(request):
    return render(request, 'core/rapports_financiers.html', {
        'total_ca': Facture.objects.aggregate(Sum('total_ttc'))['total_ttc__sum'] or 0,
    })


# =========================
# SEARCH
# =========================
@login_required
def search(request):
    q = request.GET.get('q', '')
    results = Patient.objects.filter(user__first_name__icontains=q) if q else []
    return render(request, 'core/search.html',
                  {'results': results, 'query': q})

def rendezvous_create(request):
    from .forms import RendezVousForm
    if request.method == 'POST':
        form = RendezVousForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('rendezvous_list')
    else:
        form = RendezVousForm()
    return render(request, 'core/rdv_form.html', {'form': form})


def dentiste_create(request):
    from .forms import DentisteForm
    if request.method == 'POST':
        form = DentisteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dentiste_list')
    else:
        form = DentisteForm()
    return render(request, 'core/dentiste_form.html', {'form': form})


def paiement_create(request):
    from .forms import PaiementForm
    if request.method == 'POST':
        form = PaiementForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('paiement_list')
    else:
        form = PaiementForm()
    return render(request, 'core/paiement_form.html', {'form': form})


def soin_create(request):
    from .forms import SoinForm
    if request.method == 'POST':
        form = SoinForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('soin_list')
    else:
        form = SoinForm()
    return render(request, 'core/soin_form.html', {'form': form})


def radiographie_create(request):
    from .forms import RadiographieForm
    if request.method == 'POST':
        form = RadiographieForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('radiographie_list')
    else:
        form = RadiographieForm()
    return render(request, 'core/radiographie_form.html', {'form': form})


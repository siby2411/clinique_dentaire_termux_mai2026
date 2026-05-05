from django.urls import path
from . import views

app_name = "core"

urlpatterns = [

    # Dashboard
    path('', views.dashboard, name='dashboard'),

    # Patients
    path('patients/', views.patient_list, name='patient_list'),
    path('patients/add/', views.patient_create, name='patient_add'),
    path('patients/<int:pk>/', views.patient_detail, name='patient_detail'),

    # Dentistes
    path('dentistes/', views.dentiste_list, name='dentiste_list'),
    path('dentistes/add/', views.dentiste_create, name='dentiste_add'),

    # Rendez-vous
    path('rendezvous/', views.rendezvous_list, name='rendezvous_list'),
    path('rendezvous/add/', views.rendezvous_create, name='rendezvous_add'),

    # Factures
    path('factures/', views.facture_list, name='facture_list'),
    path('factures/add/', views.facture_create, name='facture_add'),

    # Paiements
    path('paiements/', views.paiement_list, name='paiement_list'),
    path('paiements/add/', views.paiement_create, name='paiement_add'),

    # Soins
    path('soins/', views.soin_list, name='soin_list'),
    path('soins/add/', views.soin_create, name='soin_add'),

    # Radiographies
    path('radiographies/', views.radiographie_list, name='radiographie_list'),
    path('radiographies/add/', views.radiographie_create, name='radiographie_add'),

    # Présences
    path('presences/', views.presence_list, name='presence_list'),

    # Stats
    path('statistiques/', views.statistiques, name='statistiques'),
    path('rapports/', views.rapports_financiers, name='rapports_financiers'),

    # Search
    path('search/', views.search, name='search'),
]

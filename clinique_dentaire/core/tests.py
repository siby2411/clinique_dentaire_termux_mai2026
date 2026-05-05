from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Patient
from datetime import date

User = get_user_model()

class PatientModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='patient', password='test', first_name='Jean', last_name='Dupont', role='patient')
    
    def test_code_patient_generation(self):
        patient = Patient.objects.create(user=self.user, date_naissance='1990-01-01')
        self.assertIsNotNone(patient.code_patient)
        self.assertTrue(patient.code_patient.startswith('PAT-'))

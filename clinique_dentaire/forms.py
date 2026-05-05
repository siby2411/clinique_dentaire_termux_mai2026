from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model

User = get_user_model()

class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    phone = forms.CharField(max_length=20, required=True)
    adresse = forms.CharField(widget=forms.Textarea, required=True)
    role = forms.ChoiceField(choices=[('admin', 'Admin'), ('staff', 'Staff'), ('user', 'User')])

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2', 'first_name', 'last_name', 'phone', 'adresse', 'role')

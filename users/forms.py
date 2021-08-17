from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from localflavor.ro.forms import ROCNPField, ROPostalCodeField
from localflavor.ro.ro_counties import COUNTIES_CHOICES

from .models import Profile


class UserRegisterForm(UserCreationForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


class UserUpdateForm(forms.ModelForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email']


class ProfileUpdateForm(forms.ModelForm):
    
    national_id = forms.CharField(label='National_id',widget=forms.TextInput(attrs={'placeholder': 'Enter national_id...(eg. 09-2031137 D 58)'}))
    passport_number = forms.CharField(label='Passport_Number',widget=forms.TextInput(attrs={'placeholder': 'Enter passport_number...(eg. FN039802)'}))
    address_1 = forms.CharField(
        label='Address',
        widget=forms.TextInput(attrs={'placeholder': '1234 Main St'})
    )
    address_2 = forms.CharField(
        widget=forms.TextInput(attrs={'placeholder': 'Apartment or floor'})
    )
    city = forms.CharField(label='City',widget=forms.TextInput(attrs={'placeholder': 'Enter city you live in...'}))
    country = forms.CharField(label='Country currently in',widget=forms.TextInput(attrs={'placeholder': 'Enter country you live in...'}))
    postal_code = ROPostalCodeField(widget=forms.TextInput(attrs={'placeholder': 'Update your postal code...'}))

    class Meta:
        model = Profile
        fields = ['image','national_id','passport_number', 'address_1', 'address_2','country','city',
                  'postal_code']

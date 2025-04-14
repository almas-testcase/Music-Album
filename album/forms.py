from django import forms 
from .models import album_model


class albumForm(forms.ModelForm):
      class Meta:
            model = album_model
            fields = '__all__'
            help_texts = {
               'Album_Name': 'Enter first name of the musician.',
               'Album_release_date': 'Give the Release_date',
               'Phone_Number' : 'Enter a 11 digits phone number.',
               'Rating' : 'Give your honest rating'
            }
            widgets = {
            'Album_release_date': forms.DateInput(attrs={'type': 'date'}),
        }
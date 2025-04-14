from django import forms 
from .models import musician_model


class musicianForm(forms.ModelForm):
      class Meta:
            model = musician_model
            fields = '__all__'
            help_texts = {
               'First_name': 'Enter first name of the musician.',
               'Last_name': 'Enter last name of the musician.',
               'Email': 'Enter a valid email',
               'Phone_Number' : 'Enter a 11 digits phone number.',
               'Instrument_Type' : 'Mention the primary instrument they play.'
            }
from django.db import models

class musician_model(models.Model):
       First_name = models.CharField(max_length=20)
       Last_name = models.CharField(max_length=20)
       Email = models.EmailField()
       Phone_Number = models.CharField(max_length=11)
       Instrument_Type = models.CharField(max_length=30)

       def __str__(self):
              return f'{self.First_name}'
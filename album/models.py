from django.db import models
from musician.models import musician_model

# Create your models here.

class album_model(models.Model):
       Album_Name = models.CharField(max_length=40)
       Album_release_date = models.DateField()
       RATING_CHOICES = [(1,1),(2,2),(3,3),(4,4),(5,5)]
       Rating = models.IntegerField(choices=RATING_CHOICES)

       music = models.ForeignKey(musician_model,on_delete=models.CASCADE)

       def __str__(self):
              return f'{self.Album_Name}'
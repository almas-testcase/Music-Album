from django.shortcuts import render,redirect
from album.models import album_model


def home(request):
     album =album_model.objects.all()           # model er attribute dekhte chaile
    #  print(album)   
    #  for i in album:
    #       print(i)
     return render(request,'home.html',{'album':album})

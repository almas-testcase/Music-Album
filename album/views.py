from django.shortcuts import render , redirect
from .forms import albumForm
from .models import album_model


def album(request):
    if request.method == 'POST':
        form = albumForm(request.POST)
        if form.is_valid():
            # print(form.cleaned_data)
            form.save()
    else:
        form = albumForm()        
    return render(request,'album.html',{'form':form})



def edit_album(request,id):
     item = album_model.objects.get(pk=id)      # specific id dara model take dorlam
    #  print(item)
    #  print(album_model.Album_Name)
     form = albumForm(instance=item)           # oi model diye form ta prefilled kore dilam
     if request.method == 'POST':
        form = albumForm(request.POST,instance=item)
        if form.is_valid():
            form.save()
            return redirect('album')     
          
     return render(request,'album.html',{'form':form})

def delete_album(request,id):
     item =  album_model.objects.get(pk=id) 
     item.delete()
     return redirect('home')
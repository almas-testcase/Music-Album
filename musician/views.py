from django.shortcuts import render
from .forms import musicianForm


def musician(request):
    if request.method == 'POST':
        form = musicianForm(request.POST)
        if form.is_valid():
            print(form.cleaned_data)
            form.save()
    else:
        form = musicianForm()        
    return render(request,'musician.html',{'form':form})

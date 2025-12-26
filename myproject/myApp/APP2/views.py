from django.shortcuts import render, redirect
from .forms import DataForm  # hakikisha forms.py ipo
from django.contrib import messages
from . import models

def index(request):
    #display message 
    message = models.messageToForm.objects.all().order_by('-id')[:1]
    # Kama request ni POST (form imewasilishwa)
    if request.method == 'POST':
        form = DataForm(request.POST, request.FILES)  # Ondoa "or None"
        
        # Angalia kama form ni valid
        if form.is_valid():
            # Hifadhi data kwenye database
            form.save()
            
            # Onyesha ujumbe wa mafanikio
            messages.success(request, "You have successfully registered")
            
            # Tuma mtu kwenye ukurasa mwingine au futa form
            return redirect('index')  # Badala ya ku-render tena
            
        # Kama form si valid, itaonyesha errors moja kwa moja
        
    else:
        # Kwa GET request, tengeneza form tupu
        form = DataForm()
    
    # Render template na form
   
    return render(request, 'index.html', {'form': form, 'ujumbe':message})



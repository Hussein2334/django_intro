from django.shortcuts import render
from . import models

# Create home.html

def home(request):
    announcement = models.Announcements.objects.all().order_by('-id')[:4]
    programs = models.Programs.objects.all().order_by('-program_name')[:10]
    best = models.Herroes.objects.all().order_by('-id')[:1]
    return render(request, 'home.html', {'announcements':announcement,'programs':programs, 'best':best})


def about(request):
    return render(request, 'about.html')

def announcement(request):
    announcement = models.Announcements.objects.all().order_by('-id')
    return render(request, 'announcement.html', {'announcements':announcement})

def application(request):
    return render(request, 'application.html')

def courses(request):
    programs = models.Programs.objects.all().order_by('-program_name')
    return render(request, 'courses.html',{'programs':programs})

def herroes(request):
    best = models.Herroes.objects.all().order_by('id')
    return render(request, 'herroes.html', {'best':best})

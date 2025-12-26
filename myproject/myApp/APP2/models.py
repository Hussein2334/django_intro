# models.py - faili tofauti
from django.db import models
from APP1.models import Programs as Programs_from_App1
from django.utils.html import mark_safe

# Create your models here.
class Registration(models.Model):
    firstname = models.CharField(max_length=200)
    lastname = models.CharField(max_length=200)
    resident = models.CharField(max_length=200)
    phone = models.CharField(max_length=200)
    email = models.CharField(max_length=200, primary_key=True)
    tutorial_session = models.TextField(max_length=250)
    accomodation = models.TextField(max_length=250)
    disability = models.TextField(max_length=250)
    certificate = models.TextField(max_length=250)
    marital = models.CharField(max_length=250)
    passport_size = models.ImageField(upload_to='application_passports/')
    certificates = models.FileField(upload_to='application_certificates/')
    date_of_birth = models.DateField()
    create_at = models.DateTimeField(auto_now_add=True)  # Fixed: auto_now_add=True
    message = models.TextField()
    proram = models.ForeignKey(Programs_from_App1, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.firstname} {self.lastname} - {self.email}"
    def image_tags(self):
        return mark_safe('<img src="%s" width="50" style="border-radius: 4px">'%(self.passport_size.url))
    
class messageToForm(models.Model):
    message = models.CharField(max_length=200)
    create_at = models.DateTimeField(auto_now_add=True)
    closed_date = models.TimeField()
from django.db import models
from djmoney.models.fields import MoneyField
from django.utils.html import mark_safe

# Class departments
class Departments(models.Model):
    department_name = models.CharField(max_length=200, primary_key=True)
    def __str__(self):
     return self.department_name
 
 #class Programs
class Programs(models.Model):
    program_name = models.CharField(max_length=200, primary_key=True)
    program_duration = models.IntegerField()
    program_fee = MoneyField(max_digits=14, decimal_places=2, default_currency='TZS')
    date_registed = models.DateField(auto_now_add=True)
    department = models.ForeignKey(Departments, on_delete=models.CASCADE)
    
    def __str__(self):   
           return self.program_name
       
#class Courses
class Courses(models.Model):
    course_name = models.CharField(max_length=200)
    program_name = models.ForeignKey(Programs, on_delete=models.CASCADE)
    def __str__(self):
        return self.course_name
        

#class students 
class Students(models.Model):
    
    #enumarated list
    class Region_List(models.TextChoices):
        Default = 'Tanzania'
        Dodoma = 'Dodoma'
        Tanga = 'Tanga'
        Arusha = 'Arusha'
        Zanzibar = 'Zanzibar'
        
    regno = models.CharField(max_length=200, primary_key=True)
    full_name = models.CharField(max_length=200)
    passport_size = models.ImageField(upload_to='passports/')
    apllication_form = models.FileField(upload_to='applications/')
    program = models.ForeignKey(Programs, on_delete=models.CASCADE)
    date_registed = models.DateField(auto_now_add=True)
    resident = models.CharField(choices=Region_List.choices, max_length=100)
    
    def __str__(self):
        return self.regno
    def image_tags(self):
        return mark_safe('<img src="%s" width="50" style="border-radius: 4px">'%(self.passport_size.url))
    
    
    
#class herroes
class Herroes(models.Model):
    
    #enumarated list
    class Category(models.TextChoices):
        best_student = 'best_student'
        best_staff = 'best_staff'
        best_football = 'best_football_Winner'
        best_Leader = 'best_Leader'
        
        
    full_name = models.CharField(max_length=200)
    heading = models.CharField(max_length=200)
    title = models.CharField(choices=Category.choices, max_length=100)
    image = models.ImageField(upload_to='herroes/')
    date_registed = models.DateField(auto_now_add=True)
    program = models.ForeignKey(Programs, on_delete=models.CASCADE)
    department = models.ForeignKey(Departments, on_delete=models.CASCADE)
    
    def __str__(self):
        return self.full_name
    def image_tags(self):
        return mark_safe('<img src="%s" width="50" style="border-radius: 4px">'%(self.image.url))
    
    

#class Announcement
class Announcements (models.Model):
    title = models.CharField(max_length=200)
    heading = models.CharField(max_length=200)
    file = models.FileField(upload_to='announcements/')
    date_registed = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return self.title 
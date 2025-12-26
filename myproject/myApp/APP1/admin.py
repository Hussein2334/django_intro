from django.contrib import admin
from . import models

# Register your models here
#registerd departments
class DepartmentAdmin(admin.ModelAdmin):
    list_per_page = 5
    list_max_show_all = 5
    list_editable = ()
    list_display = ('department_name',)
admin.site.register(models.Departments, DepartmentAdmin)

#registed Programs
class ProgramAdmin(admin.ModelAdmin):
    list_per_page = 5
    list_max_show_all = 5
    # list_editable = ()
    list_display =('program_name', 'program_duration', 'program_fee', 'date_registed', 'department',)
admin.site.register(models.Programs, ProgramAdmin)

#registed Courses
class CoursesAdmin(admin.ModelAdmin):
    list_per_page = 5
    list_max_show_all = 5
    list_editable = ('program_name',)
    list_display = ('course_name', 'program_name',)
admin.site.register(models.Courses, CoursesAdmin)

#registed students 
class StudentsAdmin(admin.ModelAdmin):
    list_per_page = 5
    list_max_show_all = 5
    list_editable = ('full_name','program',)
    list_display = ('regno', 'full_name', 'image_tags', 'apllication_form', 'program', 'date_registed', 'resident',)
admin.site.register(models.Students, StudentsAdmin)

#registed herroes
class HerroesAdmin(admin.ModelAdmin):
    list_per_page = 5
    list_max_show_all = 5
    list_editable = ('program',)
    list_display = ('full_name', 'heading', 'title', 'image_tags', 'date_registed', 'program', 'department',)
admin.site.register(models.Herroes, HerroesAdmin)

#registed Announcements 
class AnnounementsAdmin(admin.ModelAdmin):
    list_per_page = 5
    list_max_show_all = 5
    list_editable = ('file','heading',)
    list_display = ('title', 'heading', 'file', 'date_registed',)
admin.site.register(models.Announcements, AnnounementsAdmin)



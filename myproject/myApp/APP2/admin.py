from django.contrib import admin
from . import models

# Register your models here.
class RegistrationAdmin(admin.ModelAdmin):
    list_per_page = 5
    list_max_show_all = 5
    list_editable = ( 'proram',)
    search_fields = ( 'email',)
    list_display=('firstname','lastname', 'resident', 'phone', 'email', 'tutorial_session', 'accomodation', 'disability', 'certificate', 'marital', 'image_tags', 'certificates', 'date_of_birth', 'message', 'proram',)
admin.site.register(models.Registration, RegistrationAdmin)

class MessageAdmin(admin. ModelAdmin):
    list_per_page = 5
    list_max_show_all = 5
    list_display = ('message', 'create_at', 'closed_date',)
admin.site.register(models.messageToForm, MessageAdmin)

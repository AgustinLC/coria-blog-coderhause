from django.contrib import admin
from .models import Perfil

# Register your models here.

#Registro el modelo Perfil para visualizarlo en el panel de administracion de Django
@admin.register(Perfil)
class PerfilAdmin(admin.ModelAdmin):
    #Indica los campos que se mostraran en la lista de posts en el panel de administracion
    list_display = ("id","user.username", "link_web", "avatar")
    #Indica los campos que se pueden utilizar para buscar en el panel de administracion
    search_fields = ("id", "user.username")
    #Indica que el campo slug se autocompletara con el valor del campo titulo
    prepopulated_fields = {"slug": ("titulo",)} 
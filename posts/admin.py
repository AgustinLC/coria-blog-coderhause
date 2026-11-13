from django.contrib import admin
from .models import Post

# Register your models here.

# Registra el modelo Post para visualizarlo en el panel de administracion de Django
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    #Indica los campos que se mostraran en la lista de posts en el panel de administracion
    list_display = ("id","titulo", "autor", "fecha_creacion", "estado")
    #Indica los campos que se pueden utilizar para buscar en el panel de administracion
    search_fields = ("titulo", "contenido", "autor")
    #Indica los campos que se pueden utilizar para filtrar en el panel de administracion
    list_filter = ("estado", "fecha_creacion")
    #Indica que el campo slug se autocompletara con el valor del campo titulo
    prepopulated_fields = {"slug": ("titulo",)} 
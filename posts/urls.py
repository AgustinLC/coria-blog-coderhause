from django.urls import path
from . import views

# Rutas especificas de la APP posts
app_name = 'posts'

urlpatterns = [
    path("inicio/", views.inicio, name="inicio"),
    #URL que muestra todos los posts
    path("lista_posts/", views.lista_posts, name="lista_posts"),
    path("contacto/", views.contacto, name="contacto"),
    #URL que muestra un post especifico, recibe el parametro slug
    path("detalle_post/<slug:slug>/", views.detalle_post, name="detalle_post"),
    #URL que muestra un formulario para crear un nuevo post
    path("crear_post/", views.crear_post, name="crear_post")
]
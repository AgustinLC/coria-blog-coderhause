from django.urls import path
from . import views

# Rutas especificas de la APP posts
urlpatterns = [
    path("inicio/", views.inicio, name="inicio"),
    path("lista_posts/", views.lista_posts, name="lista_posts"),
    path("contacto/", views.contacto, name="contacto"),
    path("detaller_post/<int:post_id>/", views.detalle_post, name="detalle_post")
    
]
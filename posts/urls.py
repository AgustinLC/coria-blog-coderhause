from django.urls import path
from . import views

# Rutas especificas de la APP posts
app_name = 'posts'

urlpatterns = [
    #URL que muestra todos los posts
    path("lista_posts/", views.lista_posts, name="lista_posts"),
    #URL que muestra un formulario para crear un nuevo post
    path("crear_post/", views.crear_post, name="crear_post"),
    #URL que muestra el formulario para poder editar un post, recibe slug para saber que post editar
    path("editar_post/<slug:slug>/", views.editar_post, name="editar_post"),
    #URL que elimina un post
    path("eliminar_post/<slug:slug>/", views.eliminar_post, name="eliminar_post"),
    #URL que muestra un post especifico, recibe el parametro slug para saber que post mostrar
    path("detalle_post/<slug:slug>/", views.detalle_post, name="detalle_post"),
    ]   
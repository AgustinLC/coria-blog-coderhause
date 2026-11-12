from .models import Post
from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

#Funcion/Vista para mostrar la pag principal 
def inicio (request):
    return HttpResponse("Bienvenidos a mi blog")

# Función/Vista para mostrar todos los posts
def lista_posts(request):
    posts = Post.objects.all()
    page_title = "Últimos posts"
    
    contexto = {
        "posts": posts,
        "page_title": "Últimos posts"
        }
    return render(request, "posts/lista_posts.html", contexto)

# Funcion/Vista para mostrar la pagina de contactos
def contacto (request):
    return HttpResponse("Mi contacto es:")

# Funcion/Vista para mostrar un post
def detalle_post (request, post_id):
    return HttpResponse(f'Este es un post con id = {post_id}')
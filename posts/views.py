from .models import Post
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .forms import CrearPostForm

# Create your views here.

#Funcion/Vista para mostrar la pag principal 
def inicio (request):
    return HttpResponse("Bienvenidos a mi blog")

# Función/Vista para mostrar todos los posts
def lista_posts(request):
    
    #Se obtienen todos los posts de la base de datos 
    posts = Post.objects.all() 
    
    #Crea el contexto para que el template pueda usar la  información
    contexto = {
        "posts": posts,
        "page_title": "Últimos posts"
        }
    
    return render(request, "posts/lista_posts.html", contexto)

# Funcion/Vista para crear un nuevo post
def crear_post (request):
    
    #Si la request es de tipo POST, obtene los datos que vienen y guardalos en el formulario 
    if request.method == "POST":
        form = CrearPostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("posts:lista_posts")
        
    # Si es de tipo GET, solo mostra un formulario vacio
    else:
        form = CrearPostForm()
    
    # Creamos el contexto para que el template pueda renderizar            
    contexto = {
        "form": form,
        "title_page": "Crear nuevo post",
        "texto_button": "Guardar"
    }
    
    return render(request, "posts/crear_post.html", contexto)

# Funcion/Vista para mostrar la pagina de contactos
def contacto (request):
    return HttpResponse("Mi contacto es:")

# Funcion/Vista para mostrar un post
def detalle_post (request, slug):
    
    #Obtengo un post especifico a traves del campo slug o devuelvo 404
    post = get_object_or_404(Post, slug = slug)
    
    #Crea en contexto para que el template lo pueda renderizar 
    contexto = {
        "post": post,
        "title_page": "Post especifico"
    }
    
    return render(request, "posts/detalle_post.html", contexto)


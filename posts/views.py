from .models import Post
from django.shortcuts import render, redirect, get_object_or_404
from .forms import PostForm

# Create your views here.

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
        form = PostForm(request.POST, request.FILE)
        if form.is_valid():
            form.save()
            return redirect("posts:lista_posts")
        
    # Si es de tipo GET, solo mostra un formulario vacio
    else:
        form = PostForm()
    
    # Creamos el contexto para que el template pueda renderizar            
    contexto = {
        "form": form,
        "title_page": "Crear nuevo post",
        "texto_button": "Guardar"
    }
    
    return render(request, "posts/crear_post.html", contexto)

# Funcion/Vista para editar un post
def editar_post (request, slug):
    
    #Obtengo el post que vamos a editar y lo guardo en una variable
    post = get_object_or_404(Post, slug=slug)
    
    #Si el peticion es de tipo POST obtengo los cambios que se hicieron 
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES, instance=post)
        
        #Valido que los cambios esten bien hechos y guardo
        if form.is_valid():
            form.save()
            return redirect("posts:detalle_post", slug=post.slug)
    
    #Si la peticion es tipo GET solo genera un formulario con los datos actuales del post.
    else:
        form = PostForm(instance=post)
        
    #Creamos el contexto par que el template pueda renderizar
    contexto = {
        "form": form,
        "post": post,
        "title_page": "Editar post",
        "text_button": "Guardar cambios"
    }
    
    return render(request, "posts/editar_post.html", contexto)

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

# Funcion/Vista para eliminar un post
def eliminar_post (request, slug):
    
    # Obtengo el post a traves del slug y lo guardo en una variable
    post = get_object_or_404(Post, slug=slug)
    
    #Si el usuario confirma que elimina, obtengo un metodo POST
    if request.method == "POST":
        post.delete()
        return redirect("posts:lista_posts")
    
    # Crea un contexto para que el template pueda renderizar
    contexto = {
        "post": post,
        "text_button": "Si, eliminar"
    }
    
    return render(request, "posts/eliminar_post.html", contexto)
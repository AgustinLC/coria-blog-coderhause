from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponseForbidden
from .forms import RegistroUsuarioForm, PerfilUsuarioForm
from .models import Perfil

# Create your views here.

# No se crea Funcion/Vista de login y logout porque se utilizan nativas de Django

# Funcion/Vista para registrar un usuario nuevo 
def registro_usuario(request):
    
    #Si la request es de tipo POST valido los datos y registro un usuario
    if request.method == "POST":
        form = RegistroUsuarioForm(request.POST)

        if form.is_valid():
            user = form.save()
            Perfil.objects.create(user = user)
            return redirect("accounts:login")
        
    #Si es de tipo GET solo muestro el fomulario vacio
    else:
        form = RegistroUsuarioForm()

    #Contexto para que el template pueda renderizar
    contexto ={
        "form": form,
        "title_page": "Registrarse",
        "texto_boton": "Confirmar",
    }

    return render(request, "accounts/registro.html", contexto)

# Funcion/Vista para visualizar el perfil
@login_required
def perfil(request):
    
    #Obtenemos el perfil que queremos mostrar en el template, si no tiene se le crea uno
    perfil, creado = Perfil.objects.get_or_create(user=request.user)
    
    #Creo el contexto para que el template pueda renderizar
    contexto = {
        "perfil": perfil,
        "titulo_pagina": "Perfil",
    }
    
    return render(request, "accounts/perfil.html", contexto)

# Funcion/Vista para editar un perfil de un usuario
@login_required
def editar_perfil(request):
    
    #Obtengo el perfil que quiero editar a travez de request, si no tiene, lo creo
    perfil, creado = Perfil.objects.get_or_create(user=request.user)
    
    #Verificamos que el perfil que se quiere editar sea el del usuario mismo
    if perfil.user != request.user:
        return HttpResponseForbidden("No tenes permisos para editar este perfil")
    
    #Si la peticion es de tipo POST obtenemos los datos cargados en el formulario
    if request.method == "POST":
        form = PerfilUsuarioForm(request.POST, request.FILES, instance=perfil)
        
        #Verifico que el formulario sea valido y lo guardo 
        if form.is_valid():
            form.save()
            messages.success(request, "El perfil fue editado correctamente")
            return redirect("posts:lista_posts")
        
    #Si la peticion es de tipo GET solo muestro el formulario con los datos actuales
    else:
        form = PerfilUsuarioForm(instance=perfil)
    
    #Contexto para que el template pueda renderizar
    contexto = {
        "form": form,
        "titulo_pagina": "Editar perfil",
        "texto_boton": "Guardar cambios"
    }
        
    return render (request, "accounts/editar_perfil.html", contexto)
from django.shortcuts import render, redirect
from .forms import RegistroUsuarioForm

# Create your views here.

# No se crea Funcion/Vista de login y logout porque se utilizan nativas de Django

# Funcion/Vista para registrar un usuario nuevo 
def registro_usuario(request):
    
    #Si la request es de tipo POST valido los datos y registro un usuario
    if request.method == "POST":
        form = RegistroUsuarioForm(request.POST)

        if form.is_valid():
            form.save()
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

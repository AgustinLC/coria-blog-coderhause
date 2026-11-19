from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

#Formulario para registrar un usuario (no necesita modelo porque es de Django)
class RegistroUsuarioForm(UserCreationForm):
    #Sobrescribimos email del modelo User para hacerlo obligatorio
    email = forms.EmailField(required=True)
    #Sobrescribimos nombre del modelo User para hacerlo obligatorio
    first_name = forms.CharField(required=True)
    #Sobrescribimos apellido del modelo User para hacerlo obligatorio
    last_name = forms.CharField(required=True)

    class Meta:
        #Indica el modelo que debe usar para el formulario
        model = User
        #Indica los campos que debe mostrar en el formulario
        fields = ["username", "email","first_name", "last_name", "password1", "password2"]
        #Personaliza los nombres que debe mostrar sobre los campos
        labels = {
            "username": "Nombre de usuario",
            "email": "Correo electrónico",
            "first_name": "Nombre",
            "last_name": "Apellido",
            "password1": "Contraseña",
            "password2": "Repita la contraseña",
        }
        #Personaliza y muestra texto dentro del campo 
        widgets = {
            "username": forms.TextInput(attrs={
                        "placeholder": "Escribe el nombre de usuario"
            }),
            "email": forms.TextInput(attrs={
                        "placeholder": "Escribe email"
            }),
            "first_name": forms.TextInput(attrs={
                        "placeholder": "Escribe tu nombre"
            }),
            "last_name": forms.TextInput(attrs={
                        "placeholder": "Escribe tu apellido"
            }),
            "password1": forms.PasswordInput(attrs={
                        "placeholder": "Escribe tu contraseña"
            }),
            "password2": forms.PasswordInput(attrs={
                        "placeholder": "Repite tu contraseña"
            }),
        }
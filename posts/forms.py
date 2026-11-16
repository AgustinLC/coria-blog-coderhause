from django import forms
from .models import Post

# Formulario para un post en base de datos
class PostForm(forms.ModelForm):
    class Meta:
        
        #Indica que modelo usar para crear el formulario
        model = Post
        
        #Indica que campos del modelo debe mostrar en el formulario
        fields = ["titulo", "contenido", "autor", "estado", "imagen"]
        
        #Personaliza los textos visibles y campos HTML
        labels = {
            "titulo": "Título",
            "contenido": "Contenido",
            "autor": "Autor",
            "estado": "Estado",
            "imagen": "Imagen destacada"
        }
        
        widgets = {
            "titulo": forms.TextInput(attrs={
                "placeholder": "Escribe el titulo del post"
            }),
            "contenido": forms.Textarea(attrs={
                "placeholder": "Escribe el contenido del post",
                "rows": 6
            }),
            "autor": forms.TextInput(attrs={
                "placeholder": "Nombre del autor"
            })
        }
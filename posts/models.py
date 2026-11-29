from django.db import models
from django.core.validators import MinLengthValidator
from django.utils.text import slugify
from django.conf import settings

# Create your models here.

# Modelo para los post 
class Post(models.Model):
    
    #Opciones para la seleccion de estado 
    ESTADOS = [
        ("borrador", "Borrador"),
        ("publicado", "Publicado"),
        ("archivado", "Archivado")
    ]
    
    #Atributo/Campo de modelo titulo con un maximo de 200 caracteres
    titulo = models.CharField(max_length=200, validators=[MinLengthValidator(5)])
    #Atributo/Campo de modelo contenido, donde el autor redacta el post
    contenido = models.TextField(validators=[MinLengthValidator(20)])
    #Atributo/Campo de modelo autor, donde se muestra el nombre del autor del post
    autor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,null=True, blank=True)
    #Atributo/Campo de modelo fecha, donde se indica la fechad e creaciond el posts
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    #Atributo/Campo de modelo estado, donde el auto eligue el estado en el que se encuentra el post
    estado = models.CharField(max_length=20, choices=ESTADOS, default="borrador")
    #Atributo/Campo de modelo que guarda textos compatibles con URLs
    slug = models.SlugField(max_length=220, unique=True, blank=True, null=True)
    #Atributo/Campo de modelo que guarda una URL de imagen
    imagen = models.ImageField(upload_to="posts/", null=True, blank=True)
    
    #Define metadatos o configuraciones globales que afectan el comportamiento de este modelo (Posts)
    class Meta:
        ordering = ["-fecha_creacion"] #Indica orden desc en atributo fecha_creacion
    
    #Define cómo se mostrará el objeto cuando Django necesite representarlo como texto en el panel de administracion.
    def __str__(self):
        return self.titulo
    
    # Define como se debe guardar el atributo slug, lo crea automaticamente
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.titulo)
        
        super().save(*args, **kwargs)
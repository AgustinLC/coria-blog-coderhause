from django.db import models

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
    titulo = models.CharField(max_length=200)
    #Atributo/Campo de modelo contenido, donde el autor redacta el post
    contenido = models.TextField()
    #Atributo/Campo de modelo autor, donde se muestra el nombre del autor del post
    autor = models.CharField(max_length=20)
    #Atributo/Campo de modelo fecha, donde se indica la fechad e creaciond el posts
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    #Atributo/Campo de modelo estado, donde el auto eligue el estado en el que se encuentra el post
    estado = models.CharField(max_length=20, choices=ESTADOS, default="borrador")
    
    # Atributo -> Campos de modelo 
    
    #Define metadatos o configuraciones globales que afectan el comportamiento de este modelo (Posts)
    class Meta:
        ordering = ["-fecha_creacion"] #Indica orden desc en atributo fecha_creacion
    
    #Define cómo se mostrará el objeto cuando Django necesite representarlo como texto en el panel de administracion.
    def __str__(self):
        return self.titulo
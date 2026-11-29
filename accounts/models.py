from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinLengthValidator

# Create your models here.

# El modelo de User no se crea ya que se utiliza por defecto el de Django

# Modelo para el perfil de las cuentas de usuarios
class Perfil (models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="perfil")
    biografia = models.TextField(max_length=500, blank=True, validators=[MinLengthValidator(10)])
    link_web = models.URLField(max_length=200, blank=True)
    avatar = models.ImageField(upload_to="avatares/", null=True, blank=True)
    
    #Define cómo se mostrará el objeto cuando Django necesite representarlo como texto en el panel de administracion.
    def __str__(self):
        return (f"Perfil de {self.user.username}")
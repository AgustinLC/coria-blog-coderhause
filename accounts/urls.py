from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from . import views

#Rutas especificas de la app accounts
app_name = 'accounts'

urlpatterns = [
    #URL que muestra formulario para registrarse como usuario
    path("registro_usuario/", views.registro_usuario, name="registro_usuario"),
    #URL que utiliza vista predeterminadade Django para logearse
    path("login/", LoginView.as_view(template_name="accounts/login.html"), name="login"),
    #URL que utiliza vista predeterminada de Django para deslogearse
    path("logout/", LogoutView.as_view(template_name="accounts/logout.html"), name="logout"),
    #URL que se utiliza para ver/editar el perfil del usuario
    path("editar_perfil/", views.editar_perfil, name="editar_perfil"),
]

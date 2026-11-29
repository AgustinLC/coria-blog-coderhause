from django.urls import path, reverse_lazy
from django.contrib.auth.views import LoginView, LogoutView, PasswordChangeView, PasswordChangeDoneView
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
    #URL que utiliza vista predeterminada de Django para cambiar contraseña
    path(
        "cambiar_contraseña/",
        PasswordChangeView.as_view(
            template_name="accounts/cambiar_contraseña.html",
            success_url=reverse_lazy("accounts:contraseña_cambiada"),
        ),
        name="cambiar_contraseña",
    ),
    path("contraseña_cambiada/", PasswordChangeDoneView.as_view(template_name="accounts/contraseña_cambiada.html"),name="contraseña_cambiada",),
    #URL que muestra el perfil del usuario
    path("perfil/", views.perfil, name="perfil"),
    #URL que se utiliza para editar el perfil del usuario
    path("editar_perfil/", views.editar_perfil, name="editar_perfil"),
]

"""URL configuration for the usuarios app."""

from django.urls import path

from . import views

app_name = "usuarios"  # UT5 T3 (users): namespace

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("registro/", views.registro, name="registro"),
    path("login/", views.iniciar_sesion, name="iniciar_sesion"),
    path("logout/", views.logout_action, name="cerrar_sesion"),
    path("gestionar/", views.gestionar_usuarios, name="gestionar"),
]

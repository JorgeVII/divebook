"""Views for the usuarios app: sign up, log in and user management."""

from django.contrib.auth import login, logout
from django.contrib.auth.decorators import (
    login_required,
    permission_required,
)
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User  # UT5 T4 (permissions): Django user model
from django.shortcuts import redirect, render


def inicio(request):
    """Show the users page with links to log in and sign up."""
    # UT5 T3 (users): hub page so the nav only needs one link
    return render(request, "usuarios/inicio.html")


def registro(request):
    """Show the sign up form and create the user if the data is valid."""
    if request.method == "POST":
        # UT5 T3 (sign up): form filled with the data the user sent
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()  # UT5 T3 (sign up): creates the user in the database
            return redirect("usuarios:iniciar_sesion")
    else:
        # UT5 T3 (sign up): empty form when the user just enters the page
        form = UserCreationForm()

    # UT5 T3 (sign up): reached on GET or when the form has errors
    return render(request, "usuarios/registro.html", {"form": form})


def iniciar_sesion(request):
    """Show the log in form and start the session if the credentials are right."""
    if request.method == "POST":
        # UT5 T3 (log in): request first, then the data the user sent
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())  # UT5 T3 (log in): starts the session
            return redirect("homepage")
    else:
        # UT5 T3 (log in): empty form when the user just enters the page
        form = AuthenticationForm(request)

    # UT5 T3 (log in): reached on GET or when user/password are wrong
    return render(request, "usuarios/iniciar_sesion.html", {"form": form})


def logout_action(request):
    logout(request)
    return redirect("homepage")


@login_required  # UT5 T4 (permissions): 1st check, the user must be logged in
@permission_required(
    "auth.delete_user", raise_exception=True
)  # UT5 T4 (permissions): 2nd check
def gestionar_usuarios(request):
    """List all users and delete the selected one on a valid POST."""
    mensaje = ""

    if request.method == "POST":
        # UT5 T4 (delete): the id of the user chosen in the select
        usuario_id = request.POST.get("usuario_id", "")

        if not usuario_id.isdigit():
            mensaje = "Usuario no válido"
        elif int(usuario_id) == request.user.id:
            mensaje = "No puedes eliminar tu propia cuenta"
        elif not User.objects.filter(id=usuario_id).exists():
            mensaje = "Ese usuario no existe"
        else:
            User.objects.filter(
                id=usuario_id
            ).delete()  # UT5 T4 (delete): removes the user
            mensaje = "Usuario eliminado"

    # UT5 T4 (list): read the users AFTER deleting, so the deleted one is not shown
    usuarios = User.objects.all()

    contexto = {
        "usuarios": usuarios,
        "mensaje": mensaje,
    }
    return render(request, "usuarios/gestionar.html", contexto)

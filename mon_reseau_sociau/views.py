from django.shortcuts import render
from profil.models import Profil
# from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
# vue de la base (ou toutes les autres pages disons vont prendre racines)
@login_required(login_url='account')
def base_view(request):
    profil, _=Profil.objects.get_or_create(
        utilisateur=request.user,
        defaults={"nom_affichage": request.user.get_full_name() or request.user.username},
    )
    return render(
        request,
        'base.html',
        {"profil":profil,"profil_connecte":profil},
    )
from django.shortcuts import render, redirect
# from django.db import
# ----------------------------
# ----------------------------
# l'importation du decorateur permettant de protegeant les page
from django.contrib.auth.decorators import login_required
# ---------------------------
# ---------------------------
from .froms import PublicationForm
# --------------------------
from profil.models import Profil
from publication.models import Publication
# -------------------------
# Create your views here.
# vue de la page d'accueil apres l'inscription
@login_required(login_url='account')
def accueil_views(request):
    profil, _=Profil.objects.get_or_create(
        utilisateur=request.user,
        defaults={"nom_affichage": request.user.get_full_name() or request.user.username},
    )
    publications=Publication.objects.all()
    context={"profil":profil,"profil_connecte":profil,"publications":publications}
    return render(request, 'publication/accueil.html',context)

# views qui permet d'ajouter une publication
@login_required(login_url='account')
def ajouter_publication(request):
    profil, _=Profil.objects.get_or_create(
        utilisateur=request.user,
        defaults={"nom_affichage": request.user.get_full_name() or request.user.username},
    )
    if request.method=="POST":
        form=PublicationForm(request.POST, request.FILES)
        if form.is_valid():
            publication= form.save(commit=False)
            publication.profil=profil
            publication.save()
            return redirect("profil:profil",id=profil.id)
    else:
        form=PublicationForm()
    return render(
        request,
        'publication/ajouter_publication.html',
        {"form_publication":form,"profil_connecte":profil},
    )
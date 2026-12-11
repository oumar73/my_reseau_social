from django.shortcuts import render, redirect, get_object_or_404
from django.template.loader import render_to_string
from django.http import HttpResponse, JsonResponse
from .models import Profil, Abonnement
from django.db.models import Count, Exists, OuterRef
# from .models import Abonnement
# decorate securité
from django.contrib.auth.decorators import login_required
# Create your views here.

def _get_or_create_profil(request):
    profil, _ = Profil.objects.get_or_create(
        utilisateur=request.user,
        defaults={"nom_affichage": request.user.get_full_name() or request.user.username},
    )
    return profil

# vue pour voir mon profil à moi
@login_required(login_url='account')
def mon_profil_view(request):
    profil=_get_or_create_profil(request)
    publications=profil.publications.all()
    nb_abonnement=profil.abonne.count()
    nb_abonner=profil.abonnement.count()
    context={
                "profil":profil,
                "profil_connecte":profil,
                "publications":publications,
                "est_mon_profil":True,
                'nb_abonner':nb_abonner,
                'nb_abonnement':nb_abonnement,
            }
    return render(request,'profil/profil.html',context)
    # return render(request, 'profil/mon_profil.html')

# vue qui permet de modifier mon profil
from .forms import form_modifier_profil
@login_required(login_url='account')
def modifier_mon_profil_view(request):
    profil=_get_or_create_profil(request)
    context={
        "profil":profil,
        "profil_connecte":profil,
        "formulaire_modifier_profil": None,
    }
    if request.method=="POST":
        form=form_modifier_profil(request.POST, request.FILES, instance=profil)
        if form.is_valid():
            form.save()
            return redirect('profil:mon_profil')
        context["formulaire_modifier_profil"]=form
    else:
        form=form_modifier_profil(instance=profil)
        context["formulaire_modifier_profil"]=form
    context["formulaire_modifier_profil"]=form
    return render(request, "profil/modifier_profil.html",context)

# vue pour voir les profil d'un autre utilisateur
# login_required(login_url='profil')
@login_required(login_url='account')
def profil_view(request, id):
    # mon_profil=Profil.objects.get(utilisateur=request.user)
    profil=get_object_or_404(Profil, id=id)
    mon_profil=_get_or_create_profil(request)
    publications=profil.publications.all()
    est_abonne=Abonnement.objects.filter(
        abonne=mon_profil, abonnement=profil
    ).exists()
    nb_abonnement=profil.abonne.count()
    nb_abonner=profil.abonnement.count()
    context={
        # "mon_profil":mon_profil,
        "profil":profil,
        "profil_connecte":mon_profil,
        "publications":publications,
        "est_mon_profil": (profil.utilisateur==request.user),
        'est_abonne':est_abonne,
        'nb_abonner':nb_abonner,
        'nb_abonnement':nb_abonnement,
    }
    return render(request,'profil/profil.html',context)

# la vue abonnement
@login_required(login_url='account')
def abonnement_view(request, id_profil):
    mon_profil=_get_or_create_profil(request)
    profil=get_object_or_404(Profil, id=id_profil)
    abonnement=Abonnement.objects.filter(
        abonne=mon_profil,
        abonnement=profil
    )
    if abonnement.exists():
        abonnement.delete()
        est_abonne=False
    else:
        Abonnement.objects.create(
            abonne=mon_profil,
            abonnement=profil
        )
        est_abonne=True
    return JsonResponse({'est_abonne':est_abonne})

# la vue de la page d'ajout d'autres utilisateurs
@login_required(login_url='account')
def ajout_autre_profil(request):
    profil=_get_or_create_profil(request)
    id_deja_suivi=Abonnement.objects.filter(abonne=profil).values_list('abonnement_id', flat=True)
    liste_profil_non_suivis_sans_compter=Profil.objects.exclude(id=profil.id).exclude(id__in=id_deja_suivi)
    # compte des nombre d'abonnées et d'abonnement
    profil_non_suivis_avec_compte=[]
    for p in liste_profil_non_suivis_sans_compter:
        profil_non_suivis_avec_compte.append({
            'profil':p,
            'nb_abonner':p.abonnement.count(),
            'nb_abonnement':p.abonne.count()
        })
    context={
        'profil':profil,
        'profil_connecte':profil,
        'profil_non_suivis':profil_non_suivis_avec_compte,
    }
    return render(request, 'profil/page_ajout.html',context)

# vue qui permet de chercher un profil
@login_required(login_url='account')
def rechercher_profil_view(request):
    mon_profil=_get_or_create_profil(request)

    mots_saisis=request.GET.get('q','').strip()
    if not mots_saisis:
        profils_trouves=Profil.objects.none()
    else:
        suis_je_abonner=Abonnement.objects.filter(
            abonne=mon_profil,
            abonnement=OuterRef('pk')
        )
        profils_trouves=Profil.objects.filter(
                nom_affichage__icontains=mots_saisis
            ).exclude(utilisateur=request.user).annotate(
                nbr_abonnes=Count('abonnement', distinct=True),
                nbr_abonnement=Count('abonne', distinct=True),
                est_abonne=Exists(suis_je_abonner)
            )
        

    context={
        'profil_connecte':mon_profil,
        'profils_trouves':profils_trouves,
        'nbr_profils_trouves':profils_trouves.count(),
        'mots_saisis':mots_saisis
    }
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        html=render_to_string(
            'profil/partial/contenu_page_rechercher_profil.html',
            context,
            request=request,
        )
        return JsonResponse({'html':html})
    return render(request, 'profil/rechercher_profil.html',context)

def liste_mes_abonnes(request):
    profil=_get_or_create_profil(request)
    mes_abonnes=profil.abonnement.all()
    context={
        'profil':profil,
        'profil_connecte':profil,
        'mes_abonnes':mes_abonnes,
    }
    return render(request, 'profil/mes_abonnes.html',context)

def liste_mes_abonnements(request):
    profil=_get_or_create_profil(request)
    mes_abonnements=profil.abonne.all()
    context={
        'profil':profil,
        'profil_connecte':profil,
        'mes_abonnements':mes_abonnements
    }
    return render(request, 'profil/mes_abonnements.html',context)
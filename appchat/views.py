from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.template.loader import render_to_string
# ------------------------------
from django.http import HttpResponse, JsonResponse
from profil.models import Profil
from .models import Conversation,Message,Participant_Conversation
# ------------------------------
from django.http import HttpResponseForbidden

# Create your views here.

# la vue qui permet de créer une conversation entre le profil visiteur et celui visité
@login_required(login_url='account')
def creer_conversation_View(request, profil_visite_id):
    mon_profil, _=Profil.objects.get_or_create(
        utilisateur=request.user,
        defaults={"nom_affichage": request.user.get_full_name() or request.user.username},
    )
    autre_profil=get_object_or_404(Profil, id=profil_visite_id)
    # mes_boites_conversations=Conversation.objects.filter(participants__profil=mon_profil).distinct()
    # existe_conversation_entre_les_deux=False
    existe_conversation_entre_les_deux=Conversation.objects.filter(
        participants__profil=mon_profil
    ).filter(
        participants__profil=autre_profil
    ).first()
    if existe_conversation_entre_les_deux:
        return details_conversation(request, existe_conversation_entre_les_deux.id)
    else:
        conversation_a_creer=Conversation.objects.create()
        conversation_a_creer.participants.create(profil=mon_profil)
        conversation_a_creer.participants.create(profil=autre_profil)
        return details_conversation(request, conversation_a_creer.id)
    # return HttpResponse("bouton qui permet de créer une conversation touché .....")
# fonction qui permet de supprimer une conversation
@login_required(login_url='account')
def supprimer_conversation_view(request, conversation_id):
    if request.method=="POST":
        mon_profil, _=Profil.objects.get_or_create(
            utilisateur=request.user,
            defaults={"nom_affichage": request.user.get_full_name() or request.user.username},
        )
        conversation_a_supprimer=get_object_or_404(
            Conversation,
            id=conversation_id,
            participants__profil=mon_profil,
        )
        conversation_a_supprimer.delete()
        return JsonResponse({"succes":True})
    return HttpResponse(f"bouton qui permet de supprimer la conversation {conversation_id} touché")
@login_required(login_url='account')
def epinlger_conversation_view(request, conversation_id):
    if request.method=="POST":
        mon_profil, _=Profil.objects.get_or_create(
            utilisateur=request.user,
            defaults={"nom_affichage": request.user.get_full_name() or request.user.username},
        )
        conversation=get_object_or_404(
            Conversation,
            id=conversation_id,
            participants__profil=mon_profil,
        )
        conversation.est_epingler = not conversation.est_epingler
        conversation.save()
        return JsonResponse({"est_epingler":conversation.est_epingler})
    return HttpResponse(status=405)


# la vue qui liste les conversation de l'utilisateur connecté
from django.db.models import Max
@login_required(login_url='account')
def liste_mes_conversations_view(request):
    mon_profil, _=Profil.objects.get_or_create(
        utilisateur=request.user,
        defaults={"nom_affichage": request.user.get_full_name() or request.user.username},
    )
    mes_boites_conversations=Conversation.objects.filter(participants__profil=mon_profil).distinct().annotate(
        date_dernier_message=Max("messages__date_heure")
    ).order_by("-est_epingler", "-date_dernier_message")
    information_conversation=[]
    # pour chaque conversation
    for conversation in mes_boites_conversations:
        # on retire l'utilisateut connecté pour extraire l'autre participant
        autre_participant=conversation.participants.exclude(profil=mon_profil).first()
        # on trouve le profil de l'autre participant
        autre_profil=autre_participant.profil if autre_participant else None
        # trouver le dernier message de la conversation
        dernier_message=conversation.messages.order_by('-date_heure').first()
        # compter le nombre de message non lu
        nbr_message_non_lu=conversation.messages.filter(lu=False).exclude(profil=mon_profil).count()
        # attacher les information( autre_profil et dernier_message a conversation )
        conversation.autre_profil=autre_profil
        conversation.dernier_message=dernier_message
        conversation.nbr_message_non_lu=nbr_message_non_lu
        information_conversation.append(conversation)
    context={
        'profil':mon_profil,
        'profil_connecte':mon_profil,
        'information_conversation':information_conversation,
    }
    return render(request, 'appchat/mes_conversations.html', context)

# la vue qui permet de charger les messages d'une conversation et de la poursuivre
@login_required(login_url='account')
def details_conversation(request, conversation_id):
    conversation=get_object_or_404(Conversation, id=conversation_id)
    mon_profil, _=Profil.objects.get_or_create(
        utilisateur=request.user,
        defaults={"nom_affichage": request.user.get_full_name() or request.user.username},
    )
    # on verifier que l'utilisateur connecté fait bien partie de la conversation si non on retourne un message d'erreur
    if not conversation.participants.filter(profil=mon_profil).exists():
        return HttpResponseForbidden(" Vous avez pas accès à cette conversation.")
    # on marque comme lu tous les messages de l'autre particpant
    conversation.messages.filter(lu=False).exclude(profil=mon_profil).update(lu=True)
    # récuperation de l'autre participant de la conversation (pas l'utilisateur connecté) pour afficher son nom, photo etc.
    autre_participant=conversation.participants.select_related('profil').exclude(profil=mon_profil).first()
    autre_profil=autre_participant.profil if autre_participant else None
    # recupération de tous les messages de la conversation du plus ancient au plus récent
    messages=conversation.messages.select_related('profil').order_by('date_heure')
    context={
        'conversation':conversation,
        'autre_profil':autre_profil,
        'messages':messages,
        'mon_profil':mon_profil,
        'profil_connecte':mon_profil,
    }
    return render(request, 'appchat/detail_conversation.html',context)

# vue pour envoyer un message
@login_required(login_url='account')
def envoyer_message_vue(request, conversation_id):
    conversation=get_object_or_404(Conversation, id=conversation_id)
    if request.method=="POST":
        mon_profil, _=Profil.objects.get_or_create(
            utilisateur=request.user,
            defaults={"nom_affichage": request.user.get_full_name() or request.user.username},
        )
        # on verifier que l'utilisateur connecté fait bien partie de la conversation si non on retourne un message d'erreur
        if not conversation.participants.filter(profil=mon_profil).exists():
            return HttpResponseForbidden(" Vous avez pas accès à cette conversation.")
        
        texte = request.POST.get('texte_message', '').strip()
        if not texte:
            return JsonResponse({"erreur":"Le message ne peut pas être vide."}, status=400)
        message=Message.objects.create(
            conversation=conversation,
            profil=mon_profil,
            texte_message=texte
        )
        if request.headers.get('X-Requested-With') == 'fetch':
            html=render_to_string("appchat/partial/contenu_message_unique.html", {"message":message,"mon_profil":mon_profil}, request=request)
            return JsonResponse({"html":html})
    return redirect('appchat:detail_conversation', conversation_id=conversation.id)
    
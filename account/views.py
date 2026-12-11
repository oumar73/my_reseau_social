from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordResetForm, SetPasswordForm
from django.contrib.auth.models import User
from django.contrib.auth.tokens import default_token_generator
from django.core.mail import send_mail
from django.db import transaction
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_decode, urlsafe_base64_encode

from profil.models import Profil

from .froms import ConnectionForm, FormChangePassword, InscriptionForm


def account_view(request):
    form_connection = ConnectionForm(
        data=request.POST if request.method == "POST" else None
    )
    next_url = request.POST.get("next", request.GET.get("next", ""))

    if request.method == "POST" and form_connection.is_valid():
        login(request, form_connection.get_user())
        if next_url.startswith("/") and not next_url.startswith("//"):
            return redirect(next_url)
        return redirect("publication:publication")

    return render(
        request,
        "account/connexion.html",
        {"form_connection": form_connection, "next_url": next_url},
    )


def inscription_view(request):
    formulaire_inscription = InscriptionForm(
        request.POST if request.method == "POST" else None
    )

    if request.method == "POST" and formulaire_inscription.is_valid():
        with transaction.atomic():
            user = formulaire_inscription.save(commit=False)
            user.is_active = False
            user.save()
            Profil.objects.create(
                utilisateur=user,
                nom_affichage=f"{user.first_name} {user.last_name}",
            )

            uid = urlsafe_base64_encode(force_bytes(user.pk))
            token = default_token_generator.make_token(user)
            verification_link = request.build_absolute_uri(
                reverse(
                    "Verifier_email",
                    kwargs={"uidb64": uid, "token": token},
                )
            )
            send_mail(
                "Vérification de votre compte Vibes",
                f"Cliquez sur ce lien pour vérifier votre adresse e-mail : {verification_link}",
                None,
                [user.email],
            )
        return render(request, "account/email_verification_sent.html")

    return render(
        request,
        "account/inscription.html",
        {"formulaire_inscription": formulaire_inscription},
    )


def verifier_email(request, uidb64, token):
    try:
        user_id = urlsafe_base64_decode(uidb64).decode()
        user = User.objects.get(id=user_id)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        return render(request, "account/invalid_link.html")

    if not default_token_generator.check_token(user, token):
        return render(request, "account/invalid_link.html")

    user.is_active = True
    user.save(update_fields=["is_active"])
    login(request, user)
    return render(request, "account/email_verified.html")

from django.contrib.auth import update_session_auth_hash
@login_required(login_url="account")
def password_change(request):
    user = request.user
    profil, _ = Profil.objects.get_or_create(
        utilisateur=user,
        defaults={"nom_affichage": user.get_full_name() or user.username},
    )
    if request.method == "POST":
        form = FormChangePassword(user=user,data=request.POST)
        if form.is_valid():
            form.save()
            update_session_auth_hash(request, user)
            return redirect("publication:publication")
    else:
        form = FormChangePassword(user=user)
    return render(
        request,
        "account/password_change_form.html",
        {"form": form, "profil": profil, "profil_connecte": profil},
    )


def password_forget(request):
    if request.method == "POST":
        form = PasswordResetForm(request.POST)
        if form.is_valid():
            form.save(
                request=request,
                email_template_name="account/emails/password_reset_email.html",
                subject_template_name="account/emails/password_reset_subject.txt",
            )
            return render(request, "account/password_reset_email_sent.html")
    else:
        form = PasswordResetForm()
    return render(request, "account/password_forgotten_form.html", {"form": form})


def form_verifier_email_password_forget(request, uidb64, token):
    try:
        user_id = urlsafe_base64_decode(uidb64).decode()
        user = User.objects.get(id=user_id)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        return render(request, "account/invalid_link.html")

    if not default_token_generator.check_token(user, token):
        return render(request, "account/invalid_link.html")

    if request.method == "POST":
        form = SetPasswordForm(user=user,data=request.POST)
        if form.is_valid():
            form.save()
            return render(request, "account/password_reset_complete.html")
    else:
        form = SetPasswordForm(user=user)
    return render(request, "account/password_reset_confirm.html", {"form": form})


def deconnexion_view(request):
    logout(request)
    return redirect("account")

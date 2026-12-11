
from django.urls import path
from . import views
urlpatterns = [
    path("", views.account_view, name="account"),
    path("inscription/", views.inscription_view, name="inscription"),
    path("deconnexion/",views.deconnexion_view, name="deconnexion"),
    path("password_change/", views.password_change, name="password_change"),
    path("verification-email/<uidb64>/<token>/", views.verifier_email, name="Verifier_email"),
    path("mot-de-passe-oublie/", views.password_forget, name="password_forget"),
    path("nouveau-mot-de-passe/<uidb64>/<token>/",views.form_verifier_email_password_forget,name="password_reset_confirm",),
]

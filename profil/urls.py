
from django.urls import path
from . import views
app_name="profil"
urlpatterns = [
    path("", views.mon_profil_view,name="mon_profil"),
    path("<int:id>", views.profil_view, name="profil"),
    path("abonnement_view/<int:id_profil>/",views.abonnement_view, name="abonnement"),
    path("ajout_utilisateur/",views.ajout_autre_profil,name="ajout_amis"),
    path("modifer_mon_profil",views.modifier_mon_profil_view, name="modifer_mon_profil"),
    path("rechercher_profil/",views.rechercher_profil_view, name="rechercher_profil"),
    path('liste_mes_abonnes/', views.liste_mes_abonnes, name="liste_mes_abonnes"),
    path('liste_mes_abonnements/', views.liste_mes_abonnements, name="liste_mes_abonnements"),
    
]

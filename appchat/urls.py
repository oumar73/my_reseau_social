from django.urls import path
from . import views
app_name="appchat"
urlpatterns = [
    path("", views.liste_mes_conversations_view,name="mes_conversations"),
    path("creer_conversation/<int:profil_visite_id>/", views.creer_conversation_View, name="creer_conversation"),
    path("supprimer_conversation/<int:conversation_id>",views.supprimer_conversation_view,name="supprimer_conversation"),
    path("epingler_conversation/<int:conversation_id>",views.epinlger_conversation_view, name="epingler_conversation"),
    path("detail_conversation/<int:conversation_id>",views.details_conversation, name="detail_conversation"),
    path("conversation/<int:conversation_id>/envoyer_message",views.envoyer_message_vue, name="envoyer_message"),

]

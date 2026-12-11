from django.urls import path, include
from . import views
app_name="publication"
urlpatterns = [
    path("", views.accueil_views, name='publication'),
    path('ajouter_publication/',views.ajouter_publication,name="ajouter_publication")
]

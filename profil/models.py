from django.db import models
from django.contrib.auth.models import User
# from profil.models import Profil
# Create your models here.


class Profil(models.Model):
    utilisateur=models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="profil"
    )
    photo_profil=models.ImageField(upload_to='profil/', blank=True, null=True)
    nom_affichage=models.CharField(max_length=100)
    biographie=models.TextField(max_length=600,blank=True)
    date_de_naissance=models.DateField(blank=True,null=True)
    ville=models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.nom_affichage

class Abonnement(models.Model):
    # le profil qui s'abonne
    abonne=models.ForeignKey(Profil, on_delete=models.CASCADE, related_name="abonne")
    # le profil abonné
    abonnement=models.ForeignKey(Profil, on_delete=models.CASCADE, related_name="abonnement")
    # le temps
    date_abonnement=models.DateTimeField(auto_now_add=True)
    class Meta:
        unique_together=("abonne", "abonnement")
    
    def __str__(self):
        return f" {self.abonne} est abonné à {self.abonnement} "
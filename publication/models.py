from django.db import models

# Create your models here.
from profil.models import Profil
class Publication(models.Model):
    profil=models.ForeignKey(
        Profil,
        on_delete=models.CASCADE,
        related_name="publications"
    )
    texte=models.TextField(blank=True)
    image=models.ImageField(upload_to="publication/",blank=True,null=True)
    date_publication=models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering=['-date_publication'] #les plus recentes en premier
    
    def __str__(self):
        return f" publication de {self.profil.nom_affichage} - {self.date_publication} "

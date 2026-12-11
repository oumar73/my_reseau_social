from django.db import models
from profil.models import Profil
# Create your models here.
# modele de la conversation
class Conversation(models.Model):
    est_epingler=models.BooleanField(default=False)
    date=models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Conversation {self.id}"

# modele des participant d'une conversation

class Participant_Conversation(models.Model):
    conversation=models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name='participants')
    profil=models.ForeignKey(Profil, on_delete=models.CASCADE, related_name='conversations_participees')
    date=models.DateTimeField(auto_now_add=True)
    class Meta:
        unique_together=('profil', 'conversation')

    def __str__(self):
        return f" {self.profil} dans conversation {self.conversation.id}  "
# models des messages
class Message(models.Model):
    conversation=models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name='messages')
    profil=models.ForeignKey(Profil, on_delete=models.CASCADE, related_name='messages_envoyes')
    texte_message=models.TextField(blank=True, null=True)
    lu = models.BooleanField(default=False)
    date_heure=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        apercu = self.texte_message[:30] if self.texte_message else "fichier"
        return f"{self.profil.nom_affichage} a envoyé {apercu}... "

# models des fichier(images, documents words, pdfs etc)
class Fichier(models.Model):
    type_fichier=models.CharField(
        max_length=20,
        choices=[("image", "Image"), ("document", "Document"), ("autre", "Autre")]
    )
    message=models.ForeignKey(Message, on_delete=models.CASCADE, related_name='fichiers')
    fichier=models.FileField(upload_to="messages/fichiers/")
    date=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f" {self.type_fichier} - {self.fichier.name}"
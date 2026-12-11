from django import forms
from .models import Profil

class form_modifier_profil(forms.ModelForm):
    class Meta:
        model=Profil
        fields=[
            'photo_profil',
            'nom_affichage',
            'biographie',
            'date_de_naissance',
            'ville'
        ]
        widgets={
            "photo_profil":forms.FileInput(attrs={
                "class":"form_update_profil_photo",
                "accept":"image/*",
            }),
            "nom_affichage":forms.TextInput(attrs={"placeholder":"Entrez votre nom complet","class":"form_update_profil_nom"}),
            "biographie":forms.Textarea(attrs={"placeholder":"Biographie","class":"form_update_profil_biographie"}),
            "date_de_naissance":forms.DateInput(attrs={"placeholder":"date de naissance","class":"form_update_profil_date_naissance", "type":"date"}),
            "ville":forms.TextInput(attrs={"placeholder":"ville","class":"form_update_profil_ville"})
        }
        labels={
            'photo_profil':'Photo de profil',
            'nom_affichage':'Nom complet',
            'biographie':'Biographie',
            'date_de_naissance':'Date de naissance',
            'ville':'Ville',
            # '':,
        }
from django import forms
from .models import Publication

class PublicationForm(forms.ModelForm):
    class Meta:
        model=Publication
        fields=['texte','image']
        widgets={
            'texte':forms.Textarea(attrs={
                'class':'champ_texte_publication',
                'rows':4,
                'placeholder':'Ajouter un texte'
            }),
            'image':forms.ClearableFileInput(attrs={
                "class":"Input_image"           
            })
        }
    
    def clean(self):
        self.cleaned_data=super().clean()
        texte=self.cleaned_data.get('texte')
        image=self.cleaned_data.get('image')
        if not texte and not image:
            raise forms.ValidationError("vous devez ajouter au moins un texte ou une image.")
        
        return self.cleaned_data
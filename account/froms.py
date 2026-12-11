from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, PasswordChangeForm
from django.contrib.auth.models import User


# class qui permet de créer un utilisateur
class InscriptionForm(UserCreationForm):
    last_name=forms.CharField( 
        label="nom",
        widget=forms.TextInput(attrs={'placeholder':'Votre nom de famille'})                      
    )
    first_name=forms.CharField( 
        label="prenom",
        widget=forms.TextInput(attrs={'placeholder':'Votre prenom'})                      
    )
    email=forms.EmailField( 
        label="email",
        widget=forms.TextInput(attrs={'placeholder':'Votre email'})                      
    )
    class Meta:
        model = User
        fields=['last_name','first_name','email','password1','password2']
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # ajout des placeholders aux champs par défaut de django
        self.fields['password1'].widget.attrs['placeholder']="Votre mot de passe"
        self.fields['password2'].widget.attrs['placeholder']="Confirmer le mot de passe"
        # modification des textes d'aide fourni par diango
        self.fields['password1'].help_text=""
        self.fields['password2'].help_text=""
    def clean_email(self):
        email=self.cleaned_data['email']
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("cet email est deja utilisé.")
        return email
    def save(self, commit=True):
        user=super().save(commit=False)
        user.username=self.cleaned_data['email'] #email sert de username en interne
        if commit:
            user.save()
        return user 
class ConnectionForm(AuthenticationForm):
    username=forms.EmailField(
        label="email",
        widget=forms.EmailInput(attrs={'placeholder':'Votre email'})
    )
    password=forms.CharField(
        label="mot de passe",
        widget=forms.PasswordInput(attrs={'placeholder':'Votre mot de passe'})
    )

class FormChangePassword(PasswordChangeForm):
    old_password=forms.CharField(
        label="Votre ancien mot de pass",
        widget=forms.PasswordInput(attrs={
            "placeholder":"Entrez votre ancien mot de pass"
        })
    )
    new_password1=forms.CharField(
        label="Nouveau mot de pass",
        widget=forms.PasswordInput(attrs={
            "placeholder":"Entrez votre nouveau mot de pass",
        })
    )
    new_password2=forms.CharField(
        label="Confirmer votre nouveau mot de pass",
        widget=forms.PasswordInput(attrs={
            "placeholder":"confirmer votre nouveau mot de pass",
        })
    )
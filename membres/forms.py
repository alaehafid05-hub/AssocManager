from django import forms
from .models import Membre, Fonction, Cotisation
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class MembreForm(forms.ModelForm):
    class Meta:
        model = Membre
        # PHOTO RETIRÉE DE LA LISTE
        fields = ['nom', 'prenom', 'telephone', 'email', 'fonction', 'date_inscription', 'niveau_scolarite', 'actif']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Entrez le nom'}),
            'prenom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Entrez le prénom'}),
            'telephone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+212 6XX XXX XXX'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'exemple@email.com'}),
            'fonction': forms.Select(attrs={'class': 'form-select'}),
            'date_inscription': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'niveau_scolarite': forms.Select(attrs={'class': 'form-select'}),
            'actif': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class FonctionForm(forms.ModelForm):
    class Meta:
        model = Fonction
        fields = ['titre_poste', 'responsabilite']
        widgets = {
            'titre_poste': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Titre du poste'}),
            'responsabilite': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Description des responsabilités'}),
        }


class CotisationForm(forms.ModelForm):
    class Meta:
        model = Cotisation
        fields = ['membre', 'annee', 'montant', 'statut_paiement', 'date_paiement']
        widgets = {
            'membre': forms.Select(attrs={'class': 'form-select'}),
            'annee': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '2024'}),
            'montant': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '0.00', 'step': '0.01'}),
            'statut_paiement': forms.Select(attrs={'class': 'form-select'}),
            'date_paiement': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }


class RechercheForm(forms.Form):
    recherche = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Rechercher par nom ou prénom...'}))
    fonction = forms.ModelChoiceField(queryset=Fonction.objects.all(), required=False, empty_label="Toutes les fonctions", widget=forms.Select(attrs={'class': 'form-select'}))
    niveau = forms.ChoiceField(choices=[('', 'Tous les niveaux')] + Membre.CHOIX_NIVEAU, required=False, widget=forms.Select(attrs={'class': 'form-select'}))
    actif_only = forms.BooleanField(required=False, widget=forms.CheckboxInput(attrs={'class': 'form-check-input'}))


class InscriptionForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': "Nom d'utilisateur"
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Email'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Mot de passe'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Confirmer le mot de passe'})


#=========================================================================================================================


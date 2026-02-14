from django import forms
from .models import Categorie, Produit


class CategorieForm(forms.ModelForm):
    """
    Formulaire pour créer et modifier une catégorie.
    """
    class Meta:
        model = Categorie
        fields = ['nom', 'description']
        widgets = {
            'nom': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nom de la catégorie'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Description de la catégorie (optionnel)'
            }),
        }


class ProduitForm(forms.ModelForm):
    """
    Formulaire pour créer et modifier un produit.
    """
    class Meta:
        model = Produit
        fields = ['nom', 'description', 'prix', 'categorie']
        widgets = {
            'nom': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nom du produit'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Description du produit'
            }),
            'prix': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.01',
                'placeholder': 'Prix en Fcfa'
            }),
            'categorie': forms.Select(attrs={
                'class': 'form-control'
            }),
        }

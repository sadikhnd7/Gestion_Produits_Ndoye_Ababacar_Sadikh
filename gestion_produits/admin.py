from django.contrib import admin
from .models import Categorie, Produit


@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    """
    Configuration de l'interface admin pour les catégories.
    """
    list_display = ('id', 'nom', 'description')
    search_fields = ('nom',)
    list_per_page = 20


@admin.register(Produit)
class ProduitAdmin(admin.ModelAdmin):
    """
    Configuration de l'interface admin pour les produits.
    """
    list_display = ('id', 'nom', 'prix', 'categorie')
    list_filter = ('categorie',)
    search_fields = ('nom', 'description')
    list_per_page = 20
    autocomplete_fields = ['categorie']

from django.urls import path
from . import views

urlpatterns = [
    # Routes pour les catégories
    path('categories/', views.categories_liste, name='categories_liste'),
    path('categories/ajouter/', views.categorie_ajouter, name='categorie_ajouter'),
    path('categories/modifier/<int:id>/', views.categorie_modifier, name='categorie_modifier'),
    path('categories/supprimer/<int:id>/', views.categorie_supprimer, name='categorie_supprimer'),
    
    # Routes pour les produits
    path('produits/', views.produits_liste, name='produits_liste'),
    path('produits/ajouter/', views.produit_ajouter, name='produit_ajouter'),
    path('produits/modifier/<int:id>/', views.produit_modifier, name='produit_modifier'),
    path('produits/supprimer/<int:id>/', views.produit_supprimer, name='produit_supprimer'),
]

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator
from .models import Categorie, Produit
from .forms import CategorieForm, ProduitForm


# ===== VUES POUR LES CATÉGORIES =====

def categories_liste(request):
    """
    Affiche la liste de toutes les catégories.
    """
    categories = Categorie.objects.all()
    context = {
        'categories': categories,
        'page_title': 'Liste des Catégories'
    }
    return render(request, 'categories/liste.html', context)


def categorie_ajouter(request):
    """
    Ajoute une nouvelle catégorie.
    """
    if request.method == 'POST':
        form = CategorieForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Catégorie ajoutée avec succès!')
            return redirect('categories_liste')
    else:
        form = CategorieForm()
    
    context = {
        'form': form,
        'page_title': 'Ajouter une Catégorie',
        'action': 'Ajouter'
    }
    return render(request, 'categories/form.html', context)


def categorie_modifier(request, id):
    """
    Modifie une catégorie existante.
    """
    categorie = get_object_or_404(Categorie, id=id)
    
    if request.method == 'POST':
        form = CategorieForm(request.POST, instance=categorie)
        if form.is_valid():
            form.save()
            messages.success(request, 'Catégorie modifiée avec succès!')
            return redirect('categories_liste')
    else:
        form = CategorieForm(instance=categorie)
    
    context = {
        'form': form,
        'page_title': 'Modifier une Catégorie',
        'action': 'Modifier',
        'categorie': categorie
    }
    return render(request, 'categories/form.html', context)


def categorie_supprimer(request, id):
    """
    Supprime une catégorie.
    """
    categorie = get_object_or_404(Categorie, id=id)
    
    if request.method == 'POST':
        nom_categorie = categorie.nom
        categorie.delete()
        messages.success(request, f'Catégorie "{nom_categorie}" supprimée avec succès!')
        return redirect('categories_liste')
    
    context = {
        'categorie': categorie,
        'page_title': 'Supprimer une Catégorie'
    }
    return render(request, 'categories/supprimer.html', context)


# ===== VUES POUR LES PRODUITS =====

def produits_liste(request):
    """
    Affiche la liste de tous les produits avec pagination.
    """
    produits_list = Produit.objects.select_related('categorie').all()
    
    # Pagination: 5 produits par page
    paginator = Paginator(produits_list, 5)
    page_number = request.GET.get('page')
    produits = paginator.get_page(page_number)
    
    context = {
        'produits': produits,
        'page_title': 'Liste des Produits'
    }
    return render(request, 'produits/liste.html', context)


def produit_ajouter(request):
    """
    Ajoute un nouveau produit.
    """
    if request.method == 'POST':
        form = ProduitForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Produit ajouté avec succès!')
            return redirect('produits_liste')
    else:
        form = ProduitForm()
    
    context = {
        'form': form,
        'page_title': 'Ajouter un Produit',
        'action': 'Ajouter'
    }
    return render(request, 'produits/form.html', context)


def produit_modifier(request, id):
    """
    Modifie un produit existant.
    """
    produit = get_object_or_404(Produit, id=id)
    
    if request.method == 'POST':
        form = ProduitForm(request.POST, instance=produit)
        if form.is_valid():
            form.save()
            messages.success(request, 'Produit modifié avec succès!')
            return redirect('produits_liste')
    else:
        form = ProduitForm(instance=produit)
    
    context = {
        'form': form,
        'page_title': 'Modifier un Produit',
        'action': 'Modifier',
        'produit': produit
    }
    return render(request, 'produits/form.html', context)


def produit_supprimer(request, id):
    """
    Supprime un produit.
    """
    produit = get_object_or_404(Produit, id=id)
    
    if request.method == 'POST':
        nom_produit = produit.nom
        produit.delete()
        messages.success(request, f'Produit "{nom_produit}" supprimé avec succès!')
        return redirect('produits_liste')
    
    context = {
        'produit': produit,
        'page_title': 'Supprimer un Produit'
    }
    return render(request, 'produits/supprimer.html', context)

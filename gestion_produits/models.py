from django.db import models
from django.urls import reverse


class Categorie(models.Model):
    """
    Modèle représentant une catégorie de produits.
    """
    nom = models.CharField(max_length=100, unique=True, verbose_name="Nom")
    description = models.TextField(blank=True, null=True, verbose_name="Description")

    class Meta:
        verbose_name = "Catégorie"
        verbose_name_plural = "Catégories"
        ordering = ['nom']

    def __str__(self):
        return self.nom

    def get_absolute_url(self):
        return reverse('categories_liste')


class Produit(models.Model):
    """
    Modèle représentant un produit.
    """
    nom = models.CharField(max_length=100, verbose_name="Nom")
    description = models.TextField(blank=True, null=True, verbose_name="Description")
    prix = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Prix")
    categorie = models.ForeignKey(
        Categorie,
        on_delete=models.CASCADE,
        related_name='produits',
        verbose_name="Catégorie"
    )

    class Meta:
        verbose_name = "Produit"
        verbose_name_plural = "Produits"
        ordering = ['-id']

    def __str__(self):
        return f"{self.nom} - {self.prix}€"

    def get_absolute_url(self):
        return reverse('produits_liste')

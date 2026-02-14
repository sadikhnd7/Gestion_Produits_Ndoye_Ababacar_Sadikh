 

##  Installation et Configuration

### Prérequis
- Python 
- pip 

Étapes d'installation



1. **Copier l'application dans le projet**
   - Copiez le dossier `gestion_produits` dans le répertoire du projet

2. **Configurer le projet**

Ouvrez `config/settings.py` et modifiez:

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'gestion_produits.apps.GestionProduitsConfig', # La ligne à ajouter
]


3. **Configurer les URLs principales**

Ouvrez `config/urls.py` et modifiez:

```python
from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('gestion_produits.urls')),
    path('', lambda request: redirect('produits_liste'), name='home'),
]


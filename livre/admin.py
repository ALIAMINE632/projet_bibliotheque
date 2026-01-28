from django.contrib import admin
from .models import Livre,Categorie

admin.site.register(Categorie)

@admin.register(Livre)



class LivreAdmin(admin.ModelAdmin):
    """
    Configuration de l'interface admin pour le modele Livre
    """
   
    list_display = (
    'titre',
    'auteur',
    'isbn',
    'date_publication',
    'disponible',
    'date_ajout'
    )
    
    list_filter = (
    'disponible',
    )

    # Barre de recherche
    search_fields = (
    'titre',
    'auteur',
    'isbn'
    )

    # Champs en lecture seule
    readonly_fields = (
    'date_ajout',
    'date_modification'
    )

    # Organisation des champs dans le formulaire
    fieldsets = (
    ('Informations principales', {
    'fields': (
    'titre',
    'auteur',
    'isbn'
    )}),
    ('Details du livre', {
    'fields': (
    'date_publication',
    'nombre_pages',
    'description',
    'disponible'
    )}),
    ('Informations système', {
    'fields': (
    'date_ajout',
    'date_modification'
    ),
    'classes': ('collapse',)  # Section repliable
    })
    )
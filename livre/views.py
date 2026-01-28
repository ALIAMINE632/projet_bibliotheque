from django.shortcuts import render , redirect, get_object_or_404
from .models import Livre,Categorie
from django.contrib import messages

# Create your views here.
def liste_livres(request):
    livres = Livre.objects.all()
    context={
        'livres': livres,
        'titre_page':'Liste des livres'
    }
    
    return render(request, 'livres/liste_livres.html', context)

def detail_livre(request, pk):
    livre=get_object_or_404(Livre, pk=pk)
    context={
        'livre': livre,
        'titre_page': f'Detail du livre: {livre.titre}'
    }
    
    return render(request, 'livres/detail_livre.html', context)

def ajouter_livre(request):
    categories = Categorie.objects.all()
    if request.method == 'POST':
        titre = request.POST.get('titre')
        auteur = request.POST.get('auteur')
        isbn = request.POST.get('isbn')
        date_publication = request.POST.get('date_publication')
        nombre_pages = request.POST.get('nombre_pages')
        description = request.POST.get('description')
        disponible = request.POST.get('disponible') == 'on'
        image=request.FILES.get('image')
 
 
        livre=Livre.objects.create(
            titre=titre,
            auteur=auteur,
            isbn=isbn,
            date_publication=date_publication,
            nombre_pages=nombre_pages,
            description=description,
            disponible=disponible,
            image=image
        )

        messages.success(request, f'le livre "{livre.titre}" ajouté avec succès!')
        
        return redirect('liste_livres')

    context={
        'titre_page':'Ajouter un nouveau livre',
        'categories': categories
    }
    
    return render(request, 'livres/ajouter_livre.html', context)

def ajouter_categorie(request):
    if request.method == 'POST':
        nom = request.POST.get('nom')
        description = request.POST.get('description', '')

        categorie = Categorie.objects.create(
            nom=nom,
            description=description
        )

        messages.success(request, f'la catégorie "{categorie.nom}" ajoutée avec succès!')

        return redirect('liste_categories')

    context = {
        'titre_page': 'Ajouter une nouvelle catégorie'
    }

    return render(request, 'livres/ajouter_categorie.html', context)

def modifier_livre(request, pk):
    livre=get_object_or_404(Livre, pk=pk)

    if request.method == 'POST':
        livre.titre = request.POST.get('titre')
        livre.auteur = request.POST.get('auteur')
        livre.isbn = request.POST.get('isbn')
        livre.date_publication = request.POST.get('date_publication')
        livre.nombre_pages = request.POST.get('nombre_pages')
        livre.description = request.POST.get('description', '')
        livre.disponible = request.POST.get('disponible') == 'on'
        livre.save()

        messages.success(request, f'le livre "{livre.titre}" modifié avec succès!')
        
        return redirect('liste_livres')

    context={
        'livre': livre,
        'titre_page': f'Modifier le livre: {livre.titre}'
    }
    
    return render(request, 'livres/modifier_livre.html', context)

def supprimer_livre(request, pk):
    livre=get_object_or_404(Livre, pk=pk)

    if request.method == 'POST':
        livre.delete()
        messages.success(request, f'le livre "{livre.titre}" supprimé avec succès!')
        return redirect('liste_livres')

    context={
        'livre': livre,
        'titre_page': f'Supprimer le livre: {livre.titre}'
    }
    return render(request, 'livres/supprimer_livre.html', context)


def liste_categories(request):
  
    from .models import Categorie
    categories = Categorie.objects.all()
    context={
        'categories': categories,
        
    }
    
    return render(request, 'livres/liste_categories.html', context)
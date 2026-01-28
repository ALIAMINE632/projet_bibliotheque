
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    #path('', admin.site.urls),
    path('',views.liste_livres,name='liste_livres'),
    
    path('ajouter_livre/',views.ajouter_livre,name='ajouter_livre'),
    
    path('detail_livre/<int:pk>/',views.detail_livre,name='detail_livre'),
    
    path('supprimer_livre/<int:pk>/',views.supprimer_livre,name='supprimer_livre'),
    
    path('modifier_livre/<int:pk>/',views.modifier_livre,name='modifier_livre'),
    
    path('liste_categories/',views.liste_categories,name='liste_categories'),
    
    path('ajouter_categorie/',views.ajouter_categorie,name='ajouter_categorie'),
]

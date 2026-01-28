from django.db import models 
from django.urls import reverse




# Create your models here.

class Livre(models.Model):
    
    titre = models.CharField(max_length=200,verbose_name="Titre du livre")     
    auteur = models.CharField(max_length=100,verbose_name="Auteur du livre")
    isbn=models.CharField(max_length=13, unique=True,verbose_name="ISBN")
    date_publication = models.DateField(verbose_name="Date de publication")
    nombre_pages = models.IntegerField(verbose_name="Nombre de pages")
    description = models.TextField(blank=True,null=True,verbose_name="Description du livre")
    disponible = models.BooleanField(default=True,verbose_name="Disponible")
    date_ajout = models.DateTimeField(auto_now_add=True,verbose_name="Date d'ajout")
    date_modification = models.DateTimeField(auto_now=True,verbose_name="Date de modification")
    Categorie=models.ForeignKey('Categorie', on_delete=models.SET_NULL, null=True, blank=True,verbose_name="Categorie du livre")
    image=models.ImageField(upload_to='images/', blank=True, null=True,verbose_name="Image du livre")


    class Meta:
        verbose_name = "livre"
        verbose_name_plural = "livres"
        ordering = ['-date_ajout']

    def __str__(self):
        return self.titre

    def get_absolute_url(self):
        return reverse("livre_detail", kwargs={"pk": self.pk})
    
    
#create Categorie model
class Categorie(models.Model):

    nom=models.CharField(max_length=100,verbose_name="Nom de la categorie")
    description=models.TextField(blank=True,null=True,verbose_name="Description de la categorie")

    class Meta:
        verbose_name = "Categorie"
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("Categorie_detail", kwargs={"pk": self.pk})


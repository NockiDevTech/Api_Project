
from django.db import models


class MaisonD(models.Model):
    nom =models.CharField(max_length=25)
    numeroISDN =models.CharField(max_length=255)


# Create your models here.
class Author(models.Model):
    nom = models.CharField(max_length=25)
    prenom = models.CharField(max_length=25)
    email = models.EmailField()
    edition =models.OneToOneField(to=MaisonD,related_name="edition",on_delete=models.PROTECT)
    def __str__(self):
        return self.nom

    @property
    def full_name(self):
        return f"{self.nom} - {self.prenom}"


class Categorie(models.Model):
    nom =models.CharField(max_length=25)
    def __str__(self):
        return self.nom

class Book(models.Model):
    titre =models.CharField(max_length=20)
    author =models.ForeignKey(Author,related_name="author",on_delete=models.PROTECT)
    maison =models.ForeignKey(MaisonD,related_name="maison",on_delete=models.PROTECT)
    categorie =models.ForeignKey(Categorie,related_name="categorie",on_delete=models.PROTECT)
    published =models.DateField()
    active =models.BooleanField(default=True)

    def __str__(self):
        return self.titre

    @property
    def activated(self):
        return self.active

    @property
    def desactivated(self):
        return not self.active




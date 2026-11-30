
from rest_framework import serializers

from api.models import MaisonD, Author,Categorie,Book


class MaisonDSerializers(serializers.ModelSerializer):
    class Meta:
        model =MaisonD
        fields =["id","nom","numeroISDN"]

    def validated_numeroISDN(self,value):
        if "ISDN" not in value or  value.len < 10:
            return serializers.ValidationError("Le numeor d'ISDN doit commencer pas ISDN")
        return  value



class AuthorSerializers(serializers.ModelSerializer):
    edition =MaisonDSerializers(read_only=True)
    edition_id =serializers.PrimaryKeyRelatedField(
        queryset=MaisonD.objects.all(),
        source='edition',
        write_only=True
    )
    class Meta:
        model =Author
        fields =[
            "id",
            "nom","prenom","email","edition","edition_id"
        ]

class CategorieSerializers(serializers.ModelSerializer):
    class Meta:
        model =Categorie
        fields ='__all__'



class BookSerializers(serializers.ModelSerializer):
    author =AuthorSerializers(read_only=True)
    author_id =serializers.PrimaryKeyRelatedField(
        queryset=Author.objects.all(),
        source='author',
        write_only=True)
    categorie =CategorieSerializers(read_only=True)
    categorie_id =serializers.PrimaryKeyRelatedField(
        queryset=Categorie.objects.all(),
        source="categorie",
        write_only=True
    )

    class Meta:
        model =Book
        fields =[
            "id","titre","author","maison","categorie","categorie_id","author_id","author","published"
        ]
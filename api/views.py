from django.db.models import ProtectedError
from django.shortcuts import render, get_object_or_404
from django.views import generic
from rest_framework import status,generics,mixins
from rest_framework.response import Response

# Create your views here.
from rest_framework.views import APIView
from .models import *
from .serializers import *

class MaisonApiView(APIView):
    def get(self,request):
        maison =MaisonD.objects.all()
        serializer =MaisonDSerializers(maison,many=True)
        return Response(serializer.data)


    def post(self,request):
        serializer =MaisonDSerializers(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)


    def delete(self,request):

        maison =get_object_or_404(MaisonD,id=request.data["id"])
        try:
            maison.delete()
            return Response({"message":"Maison supprimer avec succes"},status=status.HTTP_204_NO_CONTENT)

        except ProtectedError:
            return Response({
                "error":"Impossible de supprimer"
            })

    def put(self,request):
        maison =get_object_or_404(MaisonD,id=request.data["id"])
        serializer =MaisonDSerializers(instance=maison,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


class AuthorApiView(APIView):
    def get(self,request):
        author =Author.objects.all()
        serializer =AuthorSerializers(author,many=True)
        return Response(serializer.data)

    def post(self,request):
        serializer=AuthorSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)

        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


class CategorieAPiView(APIView):
    def get(self,request):
        categorie =Categorie.objects.all()
        serializer =CategorieSerializers(categorie,many=True)
        serializer.data.get('count')
        return Response(serializer.data)
        return Response(serializer.data)

    def post(self,request):
       serializer =CategorieSerializers(data=request.data)
       if serializer.is_valid():
           serializer.save()
           return Response(serializer.data,status=status.HTTP_201_CREATED)
       else:
           return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


    def put(self,request):
        categorie =get_object_or_404(Categorie,id=request.data["id"])
        serializer =CategorieSerializers(instance=categorie,data=request.data)
        if serializer.is_valid():
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


    def delete(self,request):
        categorie =get_object_or_404(Categorie,id=request.data["id"])
        categorie.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)



class BookAPiView(
  generics.ListCreateAPIView,
    generics.UpdateAPIView
):
    queryset = Book.objects.all()
    serializer_class = BookSerializers
    def get_queryset(self):
        return Book.objects.all()







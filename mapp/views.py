from django.shortcuts import get_object_or_404
from .serializers import AuthorSerializer
from .models import Author
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status



@api_view()
def all_authors(request):
    authors = Author.objects.all()
    serializer = AuthorSerializer(authors, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view()
def get_author(request, id):
    author = get_object_or_404(Author, id=id)
    serializer = AuthorSerializer(author)
    return Response(serializer.data, status=status.HTTP_200_OK)

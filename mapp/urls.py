from django.urls import path
from .views import all_authors, get_author


urlpatterns = [
    path('authors', all_authors, name="All authors"),
    path('authors/<int:id>', get_author, name='get_author')
]
from django.urls import path
from .views import index, book_detail, category_detail

urlpatterns = [
    path('', index, name='index'),
    path('books/<int:pk>/', book_detail, name='book_detail'),
    path('categories/<int:pk>/', category_detail, name='category_detail'),
]
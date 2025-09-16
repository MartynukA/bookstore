from django.shortcuts import render, get_object_or_404
from .models import Book, Category  # припускаю ці моделі

def index(request):
    categories = Category.objects.all()
    books = Book.objects.all()
    return render(request, 'books/index.html', {'categories': categories, 'books': books})

def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'books/book_detail.html', {'book': book})

def category_detail(request, pk):
    category = get_object_or_404(Category, pk=pk)
    # Якщо у Book FK називається інакше — скажіть, виправлю фільтр
    books = Book.objects.filter(category=category)
    return render(request, 'books/category_detail.html', {'category': category, 'books': books})
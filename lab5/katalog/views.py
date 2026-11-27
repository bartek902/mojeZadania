from django.shortcuts import render
from django.http import JsonResponse
from .models import Book

def index(request):
    return render(request, 'katalog/index.html')

def api_books(request):
    # 1. Pobranie wszystkich książek i posortowanie
    books = Book.objects.all().order_by('title')
    
    # 2. Filtrowanie w ORM (wykonujemy PRZED przycięciem [:5])
    available_filter = request.GET.get('available')
    if available_filter == 'true':
        books = books.filter(is_available=True)
    elif available_filter == 'false':
        books = books.filter(is_available=False)

    # 3. Ograniczenie liczby wyników (slice robi się na samym końcu)
    books = books[:5]

    data = {
        "items": [
            {
                "id": book.id,
                "title": book.title,
                "author": book.author,
                "category": book.category,
                "pages": book.pages,
                "published_year": book.published_year,
                "is_available": book.is_available
            } for book in books
        ]
    }
    return JsonResponse(data)
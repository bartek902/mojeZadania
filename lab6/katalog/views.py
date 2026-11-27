import json
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Book

def index(request):
    return render(request, 'katalog/index.html')

def api_books(request):
    # 1. Pobranie książek i posortowanie
    books = Book.objects.all().order_by('title')
    
    # 2. Filtrowanie (musi wykonać się PRZED slice'em [:5])
    available_filter = request.GET.get('available')
    if available_filter == 'true':
        books = books.filter(is_available=True)
    elif available_filter == 'false':
        books = books.filter(is_available=False)

    # 3. Przycięcie wyników na samym końcu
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

# Dodawanie książki przez POST API (Lab 6)
@require_POST
def add_book(request):
    try:
        data = json.loads(request.body)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({"ok": False, "error": "Niepoprawny format danych JSON."}, status=400)

    title = str(data.get("title", "")).strip()
    author = str(data.get("author", "")).strip()
    category = str(data.get("category", "")).strip()
    published_year = data.get("published_year")
    pages = data.get("pages", 0)
    is_available = bool(data.get("is_available", True))

    if not title:
        return JsonResponse({"ok": False, "error": "Tytuł książki jest wymagany."}, status=400)
    if not author:
        return JsonResponse({"ok": False, "error": "Autor książki jest wymagany."}, status=400)

    try:
        published_year = int(published_year)
        pages = int(pages)
    except (ValueError, TypeError):
        return JsonResponse({"ok": False, "error": "Rok wydania i liczba stron muszą być liczbami."}, status=400)

    book = Book.objects.create(
        title=title,
        author=author,
        category=category,
        published_year=published_year,
        pages=pages,
        is_available=is_available
    )

    return JsonResponse({
        "ok": True,
        "message": "Książka została dodana!",
        "item": {
            "id": book.id,
            "title": book.title,
            "author": book.author,
            "category": book.category,
            "pages": book.pages,
            "published_year": book.published_year,
            "is_available": book.is_available
        }
    }, status=201)
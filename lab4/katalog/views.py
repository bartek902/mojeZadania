import json
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Book

def index(request):
    return render(request, 'katalog/index.html')

def api_books(request):
<<<<<<< HEAD
    books = Book.objects.all().order_by('title')[:5]
=======
    
    books = Book.objects.filter(pages__gte=0) 
    
>>>>>>> 96844415f013ee1982ec6f41d5614b9b8790015a
    available_filter = request.GET.get('available')
    if available_filter == 'true':
        books = books.filter(is_available=True)
    elif available_filter == 'false':
        books = books.filter(is_available=False)

<<<<<<< HEAD
=======
    books = books.order_by('title')

    books = books[:5]

>>>>>>> 96844415f013ee1982ec6f41d5614b9b8790015a
    data = {
        "items": [
            {
                "id": book.id,
                "title": book.title,
                "author": book.author,
<<<<<<< HEAD
                "category": book.category,
                "pages": book.pages,
=======
                "category": book.category,      
                "pages": book.pages,          
>>>>>>> 96844415f013ee1982ec6f41d5614b9b8790015a
                "published_year": book.published_year,
                "is_available": book.is_available
            } for book in books
        ]
    }
<<<<<<< HEAD
    return JsonResponse(data)

# --- NOWY WIDOK DLA LAB 6: OBSŁUGA HTTP POST ---
@require_POST
def add_book(request):
    # 1. Odczyt i dekodowanie struktury JSON z ciała żądania
    try:
        data = json.loads(request.body)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({"ok": False, "error": "Niepoprawny format danych JSON."}, status=400)

    # 2. Pobranie danych z przesłanego słownika
    title = str(data.get("title", "")).strip()
    author = str(data.get("author", "")).strip()
    category = str(data.get("category", "")).strip()
    published_year = data.get("published_year")
    pages = data.get("pages", 0)
    is_available = bool(data.get("is_available", True))

    # 3. Walidacja danych po stronie backendu
    if not title:
        return JsonResponse({"ok": False, "error": "Tytuł książki jest wymagany."}, status=400)
    if not author:
        return JsonResponse({"ok": False, "error": "Autor książki jest wymagany."}, status=400)

    try:
        published_year = int(published_year)
        pages = int(pages)
    except (ValueError, TypeError):
        return JsonResponse({"ok": False, "error": "Rok wydania i liczba stron muszą być liczbami."}, status=400)

    if published_year < 1000 or published_year > 2030:
        return JsonResponse({"ok": False, "error": "Podaj poprawny rok wydania (1000 - 2030)."}, status=400)

    # 4. Zapis nowego rekordu do bazy za pomocą ORM
    book = Book.objects.create(
        title=title,
        author=author,
        category=category,
        published_year=published_year,
        pages=pages,
        is_available=is_available
    )

    # 5. Odpowiedź JSON z kodem statusu 201 Created
    return JsonResponse({
        "ok": True,
        "message": "Książka została pomyślnie dodana!",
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
=======
    return JsonResponse(data)       
>>>>>>> 96844415f013ee1982ec6f41d5614b9b8790015a

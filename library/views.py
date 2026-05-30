from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import render
from .models import Book, Reader


def book_list(request):
    mode = request.GET.get('mode', 'all')

    if mode == 'available':
        books = Book.objects.filter(reader__isnull=True)
    else:
        books = Book.objects.all()

    return render(request, 'library/book_list.html', {
        'books': books,
        'mode': mode,
    })


@login_required
@permission_required('library.view_reader', raise_exception=True)
def reader_list(request):
    readers = Reader.objects.all()
    return render(request, 'library/reader_list.html', {'readers': readers})


@login_required
@permission_required('library.view_reader', raise_exception=True)
def reader_books(request):
    readers = Reader.objects.prefetch_related('books').all()
    return render(request, 'library/reader_books.html', {'readers': readers})
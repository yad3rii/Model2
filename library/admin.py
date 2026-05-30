from django.contrib import admin
from .models import Book, Reader


@admin.register(Reader)
class ReaderAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'phone', 'email', 'registration_date')
    search_fields = ('first_name', 'last_name', 'email', 'phone')


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'publication_year', 'style', 'publisher', 'reader', 'is_available')
    search_fields = ('title', 'author', 'publisher')
    list_filter = ('style', 'publisher', 'reader')
from django.urls import path
from . import views

urlpatterns = [
    path('books/', views.book_list, name='book_list'),
    path('readers/', views.reader_list, name='reader_list'),
    path('reader-books/', views.reader_books, name='reader_books'),
]
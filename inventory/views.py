from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin # For authorization
from .models import Book
from rest_framework import viewsets
from .serializers import BookSerializer

# Require login for all inventory management views
class BookListView(LoginRequiredMixin, ListView):
    model = Book
    template_name = 'inventory/book_list.html'
    context_object_name = 'books'

class BookDetailView(LoginRequiredMixin, DetailView):
    model = Book
    template_name = 'inventory/book_detail.html'

class BookCreateView(LoginRequiredMixin, CreateView):
    model = Book
    template_name = 'inventory/book_form.html'
    fields = ['title', 'author', 'isbn', 'published_date', 'stock']
    success_url = reverse_lazy('book_list')

class BookUpdateView(LoginRequiredMixin, UpdateView):
    model = Book
    template_name = 'inventory/book_form.html'
    fields = ['title', 'author', 'isbn', 'published_date', 'stock']
    success_url = reverse_lazy('book_list')

class BookDeleteView(LoginRequiredMixin, DeleteView):
    model = Book
    template_name = 'inventory/book_confirm_delete.html'
    success_url = reverse_lazy('book_list')

class BookViewSet(viewsets.ModelViewSet):
    """
    A simple ViewSet for viewing and editing books.
    """
    queryset = Book.objects.all().order_by('title')
    serializer_class = BookSerializer
    # Add permissions if needed (e.g., IsAuthenticated)
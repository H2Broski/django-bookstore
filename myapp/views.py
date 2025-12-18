from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.http import JsonResponse
from .models import Book
from rest_framework import viewsets
from .models import Author, Publisher, Review
from .serializers import AuthorSerializer, PublisherSerializer, ReviewSerializer, BookSerializer

class HomePageView(TemplateView):
    template_name = 'myapp/home.html'

# ========== BOOK VIEWS ==========
class BookListView(ListView):
    model = Book
    template_name = 'myapp/book_list.html'
    context_object_name = 'books'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['publishers'] = Publisher.objects.all()
        context['authors'] = Author.objects.all()
        return context

class BookDetailView(DetailView):
    model = Book
    template_name = 'myapp/book_detail.html'
    context_object_name = 'book'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['reviews'] = self.object.reviews.all()
        return context

class BookCreateView(CreateView):
    model = Book
    template_name = 'myapp/book_form.html'
    fields = ['title', 'author', 'author_fk', 'publisher', 'description', 'published_date', 'published_year', 'published_month', 'isbn', 'image']
    success_url = reverse_lazy('book-list')

class BookUpdateView(UpdateView):
    model = Book
    template_name = 'myapp/book_form.html'
    fields = ['title', 'author', 'author_fk', 'publisher', 'description', 'published_date', 'published_year', 'published_month', 'isbn', 'image']
    success_url = reverse_lazy('book-list')

class BookDeleteView(DeleteView):
    model = Book
    template_name = 'myapp/book_confirm_delete.html'
    success_url = reverse_lazy('book-list')

# ========== AUTHOR VIEWS ==========
class AuthorListView(ListView):
    model = Author
    template_name = 'myapp/author_list.html'
    context_object_name = 'authors'

class AuthorDetailView(DetailView):
    model = Author
    template_name = 'myapp/author_detail.html'
    context_object_name = 'author'

class AuthorCreateView(CreateView):
    model = Author
    template_name = 'myapp/author_form.html'
    fields = ['name', 'bio']
    success_url = reverse_lazy('author-list')

class AuthorUpdateView(UpdateView):
    model = Author
    template_name = 'myapp/author_form.html'
    fields = ['name', 'bio']
    success_url = reverse_lazy('author-list')

class AuthorDeleteView(DeleteView):
    model = Author
    template_name = 'myapp/author_confirm_delete.html'
    success_url = reverse_lazy('author-list')

# ========== PUBLISHER VIEWS ==========
class PublisherListView(ListView):
    model = Publisher
    template_name = 'myapp/publisher_list.html'
    context_object_name = 'publishers'

class PublisherDetailView(DetailView):
    model = Publisher
    template_name = 'myapp/publisher_detail.html'
    context_object_name = 'publisher'

class PublisherCreateView(CreateView):
    model = Publisher
    template_name = 'myapp/publisher_form.html'
    fields = ['name', 'address', 'website']
    success_url = reverse_lazy('publisher-list')

class PublisherUpdateView(UpdateView):
    model = Publisher
    template_name = 'myapp/publisher_form.html'
    fields = ['name', 'address', 'website']
    success_url = reverse_lazy('publisher-list')

class PublisherDeleteView(DeleteView):
    model = Publisher
    template_name = 'myapp/publisher_confirm_delete.html'
    success_url = reverse_lazy('publisher-list')

# ========== REVIEW VIEWS ==========
def add_review(request, book_pk):
    book = get_object_or_404(Book, pk=book_pk)
    if request.method == 'POST':
        Review.objects.create(
            book=book,
            reviewer_name=request.POST.get('reviewer_name', 'Anonymous'),
            rating=int(request.POST.get('rating', 5)),
            content=request.POST.get('content', '')
        )
        return redirect('book-detail', pk=book_pk)
    return redirect('book-detail', pk=book_pk)

def delete_review(request, pk):
    review = get_object_or_404(Review, pk=pk)
    book_pk = review.book.pk
    if request.method == 'POST':
        review.delete()
    return redirect('book-detail', pk=book_pk)

class AuthorViewSet(viewsets.ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer

class PublisherViewSet(viewsets.ModelViewSet):
    queryset = Publisher.objects.all()
    serializer_class = PublisherSerializer

class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    HomePageView, BookCreateView, BookUpdateView, BookDeleteView, BookListView, BookDetailView,
    AuthorListView, AuthorDetailView, AuthorCreateView, AuthorUpdateView, AuthorDeleteView,
    PublisherListView, PublisherDetailView, PublisherCreateView, PublisherUpdateView, PublisherDeleteView,
    add_review, delete_review,
    AuthorViewSet, PublisherViewSet, ReviewViewSet, BookViewSet
)

# REST Framework router
router = DefaultRouter()
router.register(r'authors', AuthorViewSet, basename='api-author')
router.register(r'publishers', PublisherViewSet, basename='api-publisher')
router.register(r'reviews', ReviewViewSet, basename='api-review')
router.register(r'books', BookViewSet, basename='api-book')

urlpatterns = [
    path('', HomePageView.as_view(), name='home'),
    
    # Book URLs
    path('books/', BookListView.as_view(), name='book-list'),
    path('book/<int:pk>/', BookDetailView.as_view(), name='book-detail'),
    path('book/new/', BookCreateView.as_view(), name='book-create'),
    path('book/<int:pk>/edit/', BookUpdateView.as_view(), name='book-update'),
    path('book/<int:pk>/delete/', BookDeleteView.as_view(), name='book-delete'),
    
    # Author URLs
    path('authors/', AuthorListView.as_view(), name='author-list'),
    path('author/<int:pk>/', AuthorDetailView.as_view(), name='author-detail'),
    path('author/new/', AuthorCreateView.as_view(), name='author-create'),
    path('author/<int:pk>/edit/', AuthorUpdateView.as_view(), name='author-update'),
    path('author/<int:pk>/delete/', AuthorDeleteView.as_view(), name='author-delete'),
    
    # Publisher URLs
    path('publishers/', PublisherListView.as_view(), name='publisher-list'),
    path('publisher/<int:pk>/', PublisherDetailView.as_view(), name='publisher-detail'),
    path('publisher/new/', PublisherCreateView.as_view(), name='publisher-create'),
    path('publisher/<int:pk>/edit/', PublisherUpdateView.as_view(), name='publisher-update'),
    path('publisher/<int:pk>/delete/', PublisherDeleteView.as_view(), name='publisher-delete'),
    
    # Review URLs
    path('book/<int:book_pk>/review/add/', add_review, name='add-review'),
    path('review/<int:pk>/delete/', delete_review, name='delete-review'),
    
    # API endpoints
    path('api/', include(router.urls)),
]
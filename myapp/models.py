from django.db import models


class Author(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

class Publisher(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField(blank=True, null=True)
    website = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    author_fk = models.ForeignKey(Author, on_delete=models.SET_NULL, null=True, blank=True, related_name='books')
    publisher = models.ForeignKey(Publisher, on_delete=models.SET_NULL, null=True, blank=True, related_name='books')
    description = models.TextField(blank=True, null=True)
    published_date = models.DateField(blank=True, null=True)
    published_year = models.IntegerField(blank=True, null=True, help_text='Use if exact date unknown')
    published_month = models.IntegerField(blank=True, null=True, help_text='1-12, use with year if day unknown')
    isbn = models.CharField(max_length=13, blank=True, null=True)
    image = models.ImageField(upload_to='book_images/', blank=True, null=True)

    def __str__(self):
        return self.title

    def get_author_display(self):
        if self.author_fk:
            return self.author_fk.name
        return self.author or 'Unknown'

    def get_published_display(self):
        if self.published_date:
            return self.published_date.strftime('%B %d, %Y')
        elif self.published_year and self.published_month:
            from datetime import date
            return date(self.published_year, self.published_month, 1).strftime('%B %Y')
        elif self.published_year:
            return str(self.published_year)
        return 'Unknown'


class Review(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='reviews')
    reviewer_name = models.CharField(max_length=100, default='Anonymous')
    rating = models.IntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Review for {self.book.title} - Rating: {self.rating}'

    class Meta:
        ordering = ['-created_at']

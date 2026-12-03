
import os
import sys
import django

# Add main project folder to Python path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

# Connect Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from bookstore.models import Author, Book


# Create Authors
author1, created = Author.objects.get_or_create(
    name="John Smith",
    defaults={
        "birth_date": "1980-05-15",
        "country": "USA"
    }
)

author2, created = Author.objects.get_or_create(
    name="Ali Ahmed",
    defaults={
        "birth_date": "1985-08-20",
        "country": "Pakistan"
    }
)

author3, created = Author.objects.get_or_create(
    name="David Brown",
    defaults={
        "birth_date": "1975-03-10",
        "country": "UK"
    }
)


# Create Books
books_data = [
    {
        "title": "Python Programming",
        "author": author1,
        "published_date": "2022-01-10",
        "isbn": "ISBN001"
    },
    {
        "title": "Django for Beginners",
        "author": author1,
        "published_date": "2023-04-15",
        "isbn": "ISBN002"
    },
    {
        "title": "Web Development",
        "author": author2,
        "published_date": "2021-06-20",
        "isbn": "ISBN003"
    },
    {
        "title": "Database Systems",
        "author": author2,
        "published_date": "2024-02-12",
        "isbn": "ISBN004"
    },
    {
        "title": "Artificial Intelligence",
        "author": author3,
        "published_date": "2023-09-25",
        "isbn": "ISBN005"
    }
]

# Save books in database
for book_data in books_data:
    Book.objects.get_or_create(
        isbn=book_data["isbn"],
        defaults=book_data
    )

print("================================")
print("Authors added successfully!")
print("Books added successfully!")
print("Total Authors:", Author.objects.count())
print("Total Books:", Book.objects.count())
print("================================")

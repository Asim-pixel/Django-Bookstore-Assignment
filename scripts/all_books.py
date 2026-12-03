
import os
import sys
import django

# Setup Django
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from bookstore.models import Book

# Get all books from database
books = Book.objects.all()

print("\n========== ALL BOOKS ==========\n")

if books.exists():
    for book in books:
        print("Book ID:", book.id)
        print("Title:", book.title)
        print("Author:", book.author.name)
        print("Published Date:", book.published_date)
        print("ISBN:", book.isbn)
        print("-----------------------------")
else:
    print("No books found.")

print("\nTotal Books:", books.count())

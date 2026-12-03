
import os
import sys
import django

# Setup Django
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from bookstore.models import Book

# Get Book ID from user
book_id = input("Enter Book ID: ")

try:
    book = Book.objects.get(pk=book_id)

    print("\n========== BOOK DETAILS ==========")
    print("Book ID:", book.id)
    print("Title:", book.title)
    print("Author:", book.author.name)
    print("Published Date:", book.published_date)
    print("ISBN:", book.isbn)

except Book.DoesNotExist:
    print("Sorry! Book not found.")

except ValueError:
    print("Please enter a valid Book ID.")

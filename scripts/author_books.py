
import os
import sys
import django

# Setup Django
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from bookstore.models import Author

# Get Author ID
author_id = input("Enter Author ID: ")

try:
    author = Author.objects.get(pk=author_id)

    print("\n========== AUTHOR DETAILS ==========")
    print("Author ID:", author.id)
    print("Name:", author.name)
    print("Birth Date:", author.birth_date)
    print("Country:", author.country)

    print("\nBooks Written by", author.name)

    books = author.books.all()

    if books.exists():
        for book in books:
            print("Book Title:", book.title)
            print("ISBN:", book.isbn)
            print("-------------------------")
    else:
        print("This author has no books.")

except Author.DoesNotExist:
    print("Author not found.")

except ValueError:
    print("Please enter a valid Author ID.")

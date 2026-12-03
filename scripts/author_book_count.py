
import os
import sys
import django

# Setup Django
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from bookstore.models import Author
from django.db.models import Count

# Get all authors with their book count
authors = Author.objects.annotate(
    total_books=Count('books')
)

print("\n======= AUTHORS AND BOOK COUNTS =======\n")

for author in authors:
    print("Author ID:", author.id)
    print("Author Name:", author.name)
    print("Country:", author.country)
    print("Total Books:", author.total_books)
    print("--------------------------------------")

print("\nTotal Authors:", authors.count())

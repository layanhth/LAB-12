from django.contrib import admin
from .models import Book, Publisher, Author, Book_lab9
from .models import Address2, Student2

admin.site.register(Book)
admin.site.register(Publisher)
admin.site.register(Author)
admin.site.register(Book_lab9)
from .models import Address, Student

admin.site.register(Address)
admin.site.register(Student)

admin.site.register(Address2)
admin.site.register(Student2)
from django.forms import ModelForm
from django import forms
from .models import Book, Student
from .models import Student2
from .models import Product

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'price']


class StudentForm(forms.ModelForm):

    class Meta:
        model = Student
        fields = '__all__'

class Student2Form(forms.ModelForm):

    class Meta:
        model = Student2
        fields = '__all__'

class ProductForm(forms.ModelForm):

    class Meta:
        model = Product
        fields = '__all__'
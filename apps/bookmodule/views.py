from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Book_lab9
from django.db.models import F, ExpressionWrapper, FloatField, Sum
from .models import Book_lab9, Publisher
from django.db.models import Q
from django.db.models import Count, Sum, Avg, Max, Min
from .models import Book
from .forms import BookForm
from .models import Student
from .forms import StudentForm
from .models import Student2
from .forms import Student2Form
from .models import Product
from .forms import ProductForm
from django.contrib.auth.decorators import login_required

@login_required

def index2(request, val1=0):
    try:
        val1 = int(val1)
        return HttpResponse("value1 = " + str(val1))
    except:
        return HttpResponse("error, expected val1 to be integer")


def viewbook(request, bookId):
    book1 = {'id':123, 'title':'Continuous Delivery', 'author':'J. Humble and D. Farley'}
    book2 = {'id':456, 'title':'Secrets of Reverse Engineering', 'author':'E. Eilam'}

    targetBook = None

    if book1['id'] == bookId:
        targetBook = book1
    if book2['id'] == bookId:
        targetBook = book2

    context = {'book': targetBook}
    return render(request, 'bookmodule/show.html', context)


def index(request):
    return render(request, "bookmodule/index.html")

def list_books(request):
    return render(request, 'bookmodule/list_books.html')

def viewbook(request, bookId):
    return render(request, 'bookmodule/one_book.html')

def aboutus(request):
    return render(request, 'bookmodule/aboutus.html')

def html5_links(request):
    return render(request, 'bookmodule/html5/links.html')

def html5_formatting(request):
    return render(request, 'bookmodule/html5/text/formatting.html')

def html5_listing(request):
    return render(request, 'bookmodule/html5/listing.html')

def html5_tables(request):
    return render(request, 'bookmodule/html5/tables.html')

def search(request):
    if request.method == "POST":
        string = request.POST.get('keyword').lower()
        isTitle = request.POST.get('option1')
        isAuthor = request.POST.get('option2')

        books = __getBooksList()
        newBooks = []

        for item in books:
            contained = False

            if isTitle and string in item['title'].lower():
                contained = True

            if not contained and isAuthor and string in item['author'].lower():
                contained = True

            if contained:
                newBooks.append(item)

        return render(request, 'bookmodule/bookList.html', {'books': newBooks})

    return render(request, 'bookmodule/search.html')

def __getBooksList():
    book1 = {'id':12344321, 'title':'Continuous Delivery', 'author':'J.Humble and D. Farley'}
    book2 = {'id':56788765,'title':'Reversing: Secrets of Reverse Engineering', 'author':'E. Eilam'}
    book3 = {'id':43211234, 'title':'The Hundred-Page Machine Learning Book', 'author':'Andriy Burkov'}
    return [book1, book2, book3]

def simple_query(request):
    mybooks = Book.objects.filter(title__icontains='and')
    return render(request, 'bookmodule/bookList.html', {'books': mybooks})

def complex_query(request):
    mybooks = Book.objects.filter(author__isnull=False).filter(title__icontains='and').filter(edition__gte=2).exclude(price__lte=100)[:10]
    if len(mybooks)>=1:
        return render(request, 'bookmodule/bookList.html', {'books':mybooks})
    else:
        return render(request, 'bookmodule/index.html')

def lab8_task1(request):
    books = Book.objects.filter(Q(price__lte=80))
    return render(request, 'bookmodule/lab8_task1.html', {'books': books})

def lab8_task2(request):
    books = Book.objects.filter(
        Q(edition__gt=3) &
        (Q(title__icontains='qu') | Q(author__icontains='qu'))
    )
    return render(request, 'bookmodule/lab8_task2.html', {'books': books})

def lab8_task3(request):
    books = Book.objects.filter(
        Q(edition__lte=3) &
        ~(Q(title__icontains='qu') | Q(author__icontains='qu'))
    )
    return render(request, 'bookmodule/lab8_task3.html', {'books': books})

def lab8_task4(request):
    books = Book.objects.all().order_by('title')
    return render(request, 'bookmodule/lab8_task4.html', {'books': books})

def lab8_task5(request):
    stats = Book.objects.aggregate(
        count=Count('id'),
        total_price=Sum('price'),
        avg_price=Avg('price'),
        max_price=Max('price'),
        min_price=Min('price')
    )
    return render(request, 'bookmodule/lab8_task5.html', {'stats': stats})

def lab9_task1(request):
    total_books = Book_lab9.objects.count()

    books = Book_lab9.objects.annotate(
        percentage=ExpressionWrapper(
            (F('quantity') * 100.0) / total_books,
            output_field=FloatField()
        )
    )

    return render(request, 'bookmodule/lab9_task1.html', {'books': books})

def lab9_task2(request):
    publishers = Publisher.objects.annotate(
        total_stock=Sum('book_lab9__quantity')
    )

    return render(request, 'bookmodule/lab9_task2.html', {'publishers': publishers})


def lab9_task3(request):
    publishers = Publisher.objects.annotate(
        oldest_book_date=Min('book_lab9__pubdate')
    )

    return render(request, 'bookmodule/lab9_task3.html', {'publishers': publishers})

def lab9_task4(request):
    publishers = Publisher.objects.annotate(
        avg_price=Avg('book_lab9__price'),
        min_price=Min('book_lab9__price'),
        max_price=Max('book_lab9__price')
    )

    return render(request, 'bookmodule/lab9_task4.html', {'publishers': publishers})

def lab9_task5(request):
    publishers = Publisher.objects.annotate(
        high_rated_count=Count('book_lab9', filter=Q(book_lab9__rating__gte=4))
    )

    return render(request, 'bookmodule/lab9_task5.html', {'publishers': publishers})

def lab9_task6(request):
    publishers = Publisher.objects.annotate(
        filtered_books=Count(
            'book_lab9',
            filter=Q(
                book_lab9__price__gt=50,
                book_lab9__quantity__gte=1,
                book_lab9__quantity__lt=5
            )
        )
    )

    return render(request, 'bookmodule/lab9_task6.html', {'publishers': publishers})

def list_books(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/listbooks.html', {'books': books})


def add_book(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        price = request.POST.get('price')

        Book.objects.create(title=title, author=author, price=price)

        return redirect('list_books')

    return render(request, 'bookmodule/addbook.html')


def edit_book(request, id):
    book = Book.objects.get(id=id)

    if request.method == 'POST':
        book.title = request.POST.get('title')
        book.author = request.POST.get('author')
        book.price = request.POST.get('price')
        book.save()

        return redirect('list_books')

    return render(request, 'bookmodule/editbook.html', {'book': book})


def delete_book(request, id):
    book = Book.objects.get(id=id)
    book.delete()
    return redirect('list_books')


def list_books_form(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/listbooks_form.html', {'books': books})


def add_book_form(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list_books_form')
    else:
        form = BookForm()

    return render(request, 'bookmodule/addbook_form.html', {'form': form})


def edit_book_form(request, id):
    book = Book.objects.get(id=id)

    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('list_books_form')
    else:
        form = BookForm(instance=book)

    return render(request, 'bookmodule/editbook_form.html', {'form': form})


def delete_book_form(request, id):
    book = Book.objects.get(id=id)
    book.delete()
    return redirect('list_books_form')

def student_list(request):

    students = Student.objects.all()

    return render(request,
                  'bookmodule/student_list.html',
                  {'students': students})


def add_student(request):

    if request.method == 'POST':

        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('student_list')

    else:
        form = StudentForm()

    return render(request,
                  'bookmodule/add_student.html',
                  {'form': form})


def update_student(request, id):

    student = Student.objects.get(id=id)

    if request.method == 'POST':

        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            return redirect('student_list')

    else:
        form = StudentForm(instance=student)

    return render(request,
                  'bookmodule/add_student.html',
                  {'form': form})


def delete_student(request, id):

    student = Student.objects.get(id=id)

    student.delete()

    return redirect('student_list')


def student2_list(request):

    students = Student2.objects.all()

    return render(request,
                  'bookmodule/student2_list.html',
                  {'students': students})


def add_student2(request):

    if request.method == 'POST':

        form = Student2Form(request.POST)

        if form.is_valid():
            form.save()
            return redirect('student2_list')

    else:
        form = Student2Form()

    return render(request,
                  'bookmodule/add_student2.html',
                  {'form': form})


def product_list(request):

    products = Product.objects.all()

    return render(request,
                  'bookmodule/product_list.html',
                  {'products': products})

def add_product(request):

    if request.method == 'POST':

        form = ProductForm(request.POST,
                           request.FILES)

        if form.is_valid():
            form.save()
            return redirect('product_list')

    else:
        form = ProductForm()

    return render(request,
                  'bookmodule/add_product.html',
                  {'form': form})
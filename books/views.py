from datetime import date
from django.db.models import Max
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import Books, Members, Loans
from .forms import BookForm, MemberForm, LoanForm
from django.contrib.auth.forms import UserCreationForm
@login_required
def add_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('book_list')

    else:
        form = BookForm()

    return render(request, 'books/add_book.html', {
        'form': form
    })
@login_required
def book_list(request):
    search_query = request.GET.get('q', '')

    if search_query:
        books = Books.objects.filter(
            book_name__icontains=search_query
        ) | Books.objects.filter(
            author__icontains=search_query
        )
    else:
        books = Books.objects.all()

    return render(request, 'books/book_list.html', {
        'books': books,
        'search_query': search_query
    })
@login_required
def book_detail(request, book_id):
    book = Books.objects.get(book_id=book_id)

    return render(request, 'books/book_detail.html', {
        'book': book
    })
@login_required
def edit_book(request, book_id):
    book = get_object_or_404(Books, book_id=book_id)

    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        form.fields['book_id'].disabled = True

        if form.is_valid():
            form.save()
            return redirect('book_detail', book_id=book.book_id)

    else:
        form = BookForm(instance=book)
        form.fields['book_id'].disabled = True

    return render(request, 'books/edit_book.html', {
        'form': form,
        'book': book
    })
@login_required
def delete_book(request, book_id):
    book = get_object_or_404(Books, book_id=book_id)

    if request.method == 'POST':
        book.delete()
        return redirect('book_list')

    return render(request, 'books/delete_book.html', {
        'book': book
    })
@login_required
def member_list(request):
    members = Members.objects.all()

    return render(request, 'books/member_list.html', {
        'members': members
    })
@login_required
def add_member(request):
    if request.method == 'POST':
        form = MemberForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('member_list')

    else:
        form = MemberForm()

    return render(request, 'books/add_member.html', {
        'form': form
    })
@login_required
def edit_member(request, member_id):
    member = get_object_or_404(Members, member_id=member_id)

    if request.method == 'POST':
        form = MemberForm(request.POST, instance=member)

        if form.is_valid():
            form.save()
            return redirect('member_list')

    else:
        form = MemberForm(instance=member)

    return render(request, 'books/edit_member.html', {
        'form': form,
        'member': member
    })
@login_required
def delete_member(request, member_id):
    member = get_object_or_404(Members, member_id=member_id)

    has_loans = Loans.objects.filter(member_id=member_id).exists()

    if request.method == 'POST' and not has_loans:
        member.delete()
        return redirect('member_list')

    return render(request, 'books/delete_member.html', {
        'member': member,
        'has_loans': has_loans
    })
@login_required
def issue_book(request):
    if request.method == 'POST':
        form = LoanForm(request.POST)

        if form.is_valid():
            book = form.cleaned_data['book']

            active_loans = Loans.objects.filter(
                book=book,
                return_date__isnull=True
            ).count()

            if active_loans >= book.total_copies:
                form.add_error(None, 'No available copies of this book.')
            else:
                loan = form.save(commit=False)

                highest_id = Loans.objects.aggregate(
                    Max('loan_id')
                )['loan_id__max'] or 0

                loan.loan_id = highest_id + 1
                loan.save()

                return redirect('book_list')

    else:
        form = LoanForm()

    return render(request, 'books/issue_book.html', {
        'form': form
    })
@login_required
def issued_books(request):
    loans = Loans.objects.select_related(
        'book',
        'member'
    ).order_by('-loan_id')

    return render(request, 'books/issued_books.html', {
        'loans': loans
    })
@login_required
def return_book(request, loan_id):
    loan = get_object_or_404(Loans, loan_id=loan_id)

    if request.method == 'POST' and loan.return_date is None:
        loan.return_date = date.today()
        loan.save(update_fields=['return_date'])

    return redirect('issued_books')
@login_required
def overdue_books(request):
    loans = Loans.objects.filter(
        due_date__lt=date.today(),
        return_date__isnull=True
    ).select_related('book', 'member')

    return render(request, 'books/overdue_books.html', {
        'loans': loans
    })
@login_required
def dashboard(request):
    total_books = Books.objects.count()
    total_members = Members.objects.count()

    active_loans = Loans.objects.filter(
        return_date__isnull=True
    ).count()

    returned_books = Loans.objects.filter(
        return_date__isnull=False
    ).count()

    overdue_count = Loans.objects.filter(
        due_date__lt=date.today(),
        return_date__isnull=True
    ).count()

    total_copies = sum(
        book.total_copies or 0 for book in Books.objects.all()
    )

    available_copies = total_copies - active_loans

    return render(request, 'books/dashboard.html', {
        'total_books': total_books,
        'total_members': total_members,
        'active_loans': active_loans,
        'returned_books': returned_books,
        'overdue_count': overdue_count,
        'available_copies': available_copies
    })
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', {
        'form': form
    })
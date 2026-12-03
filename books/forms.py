from django import forms
from .models import Books, Members, Loans


class BookForm(forms.ModelForm):

    class Meta:
        model = Books
        fields = [
            'book_id',
            'book_name',
            'author',
            'category',
            'price',
            'published_year',
            'total_copies'
        ]
class MemberForm(forms.ModelForm):
    class Meta:
        model = Members
        fields = [
    'member_name',
    'phone',
    'email',
    'join_date'
]
class LoanForm(forms.ModelForm):
    class Meta:
        model = Loans
        fields = [
            'book',
            'member',
            'issue_date',
            'due_date'
        ]

        widgets = {
            'issue_date': forms.DateInput(attrs={'type': 'date'}),
            'due_date': forms.DateInput(attrs={'type': 'date'}),
        }
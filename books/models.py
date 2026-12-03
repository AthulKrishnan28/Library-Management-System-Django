
from django.db import models


class Books(models.Model):
    book_id = models.IntegerField(primary_key=True)
    book_name = models.CharField(max_length=100)
    author = models.CharField(max_length=100, blank=True, null=True)
    category = models.ForeignKey(
        'Categories',
        models.DO_NOTHING,
        db_column='category_id',
        blank=True,
        null=True
    )
    price = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True)
    published_year = models.IntegerField(blank=True, null=True)
    total_copies = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'books'

    def __str__(self):
        return self.book_name
class Categories(models.Model):
    category_id = models.IntegerField(primary_key=True)
    category_name = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'categories'

    def __str__(self):
        return self.category_name
class Members(models.Model):
    member_id = models.IntegerField(primary_key=True)
    member_name = models.CharField(max_length=100)
    phone = models.CharField(unique=True, max_length=15, blank=True, null=True)
    email = models.CharField(unique=True, max_length=100, blank=True, null=True)
    join_date = models.DateField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'members'

    def __str__(self):
        return self.member_name
class Loans(models.Model):
    loan_id = models.IntegerField(primary_key=True)

    book = models.ForeignKey(
        'Books',
        models.DO_NOTHING,
        db_column='book_id',
        blank=True,
        null=True
    )

    member = models.ForeignKey(
        'Members',
        models.DO_NOTHING,
        db_column='member_id',
        blank=True,
        null=True
    )

    issue_date = models.DateField()
    due_date = models.DateField()
    return_date = models.DateField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'loans'

    def __str__(self):
        return f"Loan {self.loan_id}"
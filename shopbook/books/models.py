from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class Author(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    birth_date = models.DateField(blank=True, null=True)
    country = models.CharField(max_length=50, default="Unknown")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Book(models.Model):
    title = models.CharField(max_length=200)  # 1
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="books")  # 2
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name="books")  # 3
    published_date = models.DateField(blank=True, null=True)  # 4
    price = models.DecimalField(max_digits=6, decimal_places=2, default=0.00)  # 5
    stock = models.PositiveIntegerField(default=0)  # 6
    is_available = models.BooleanField(default=True)  # 7
    language = models.CharField(max_length=50, default="English")  # 8

    def __str__(self):
        return self.title

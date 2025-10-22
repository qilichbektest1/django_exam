from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=255)
    birth_year = models.IntegerField()
    def __str__(self):
        return f"{self.name} ({self.birth_year})"

class Book(models.Model):
    title = models.CharField(max_length=255)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    price = models.FloatField()
    stock = models.IntegerField()

    def __str__(self):
        return f"{self.title} - {self.author.name}"


class Customer(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)

    def __str__(self):
        return f"{self.name} ({self.email})"

class Order(models.Model):
    customer = models.ForeignKey('Customer', on_delete=models.CASCADE)
    book = models.ForeignKey('Book', on_delete=models.CASCADE)
    quantity = models.IntegerField()

    def total_price(self) -> float:
        return self.book.price * self.quantity


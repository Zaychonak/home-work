from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length = 255)
    images = models.ImageField(upload_to = 'medias/')

    def __str__(self):
        return self.name


class Product(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    images = models.ImageField(upload_to = 'medias/')
    new_pro = models.BooleanField(default=False)

    def __str__(self):
        return self.name

class Likes(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product_like = models.ManyToManyField(Product)

    def __str__(self):
        return self.user.username


class Otsiv(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    stars = models.IntegerField(default=5)
    name = models.CharField(max_length=255)
    comment = models.TextField(null=True)

    def __str__(self):
        return f' {self.name} {self.product} '
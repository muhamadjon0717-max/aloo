from django.db import models

from django.db import models
from django.utils.text import slugify


class Product(models.Model):
    name = models.CharField(max_length=255, verbose_name="Mahsulot nomi")
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField(verbose_name="Tavsif")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Narxi")
    image = models.ImageField(upload_to="products/", blank=True, null=True)
    quantity = models.PositiveIntegerField(default=0, verbose_name="Miqdori")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Mahsulot"
        verbose_name_plural = "Mahsulotlar"
        ordering = ["-created_at"]


# class Profile(models.Models):
#     user = models.OneToOnefiled(User, on_delate=models.CASCADE)
#     bio = model.TextField()
#     image = model.Imagefield(upload_to = '/profile')
#
# class Course(models.Model):
#     name = models.CharField(max_length= 200)
#
# class Student(models.Model):
#     name = models.CharField(max_length=200)
#     course = models.ForeignKey(Course,on_delate=models.CASCADE)
#

class Subject(models.Model):
    name = models.CharField(max_length=200)

class Student(models.Model):
    name = models.CharField(max_length=200)
    subject = ManyToManyField(Subject)

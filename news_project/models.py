from django.db import models
from django.utils import timezone

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=240)

    def __str__(self):
        return self.name

class News(models.Model):
    class Status(models.TextChoices):
        Draft = "DF", "Draft"
        Published = "PB", "Published"

    title = models.CharField(max_length=320)
    slug = models.SlugField(max_length=120)
    image = models.ImageField(upload_to='news/images/')
    body = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    published_at = models.DateTimeField(timezone.now)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    status = models.CharField(choices=Status.choices, max_length=2, default=Status.Draft)

    class Meta:
        ordering = ['-published_at']

    def __str__(self):
        return self.title





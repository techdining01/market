from django.db import models
from django.urls import reverse


class Category(models.Model):
    name = models.CharField(max_length=70, unique=True)
    slug = models.SlugField(max_length=70, unique=True)
    description = models.TextField(blank=True)
    cat_image = models.ImageField(upload_to="photo/categories")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"
        ordering = ['-created_at']

    def get_url(self):
        return reverse("product_category", args=[self.slug])

    def __str__(self):
        return self.name

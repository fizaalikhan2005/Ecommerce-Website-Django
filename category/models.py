from django.db import models

# Create your models here.
class Category(models.Model):
    category_name = models.CharField(max_length=250, unique=True)
    slug = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    cat_image = models.ImageField(upload_to='photos/category', blank=True)

    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.category_name
    
    #in setting register custom user model then register in admin
from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=255, verbose_name='Название книги')
    author = models.CharField(max_length=255, verbose_name='Автор')
    description = models.TextField(blank=True, null=True)
    price = models.IntegerField(verbose_name='Цена')
    published_date = models.DateField(verbose_name='Дата публикации')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = 'Книга'
        verbose_name_plural = 'Книги'
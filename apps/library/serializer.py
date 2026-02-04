from rest_framework import serializers
from apps.library.models import Book

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = [
            'id',
            'title',
            'author',
            'description', 
            'price', 
            'published_date',
        ]

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Цена должна быть больше 0.")
        return value

    def validate_title(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("Название должно быть минимум 3 символа!")
        return value
    
    def validate_author(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("Имя автора должно быть минимум 3 символа!")
        return value
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from django.core.cache import cache
from apps.library.models import Book
from apps.library.serializer import BookSerializer


class BookListAPIView(APIView):
    def get(self, request):
        cache_key = "book_list"
        books = cache.get(cache_key)

        if not books:
            queryset = Book.objects.all().order_by('-created_at')
            serializer = BookSerializer(queryset, many=True)
            books = serializer.data
            cache.set(cache_key, books, timeout=60)  

        return Response(books)

    def post(self, request):
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            cache.delete("book_list")  
            return Response(serializer.data, status=status.HTTP_201)
        return Response(serializer.errors, status=status.HTTP_400)

class BookDetailAPIView(APIView):
    def get(self, request, pk):
        book = get_object_or_404(Book, pk=pk)
        serializer = BookSerializer(book)
        return Response(serializer.data)

    def put(self, request, pk):
        book = get_object_or_404(Book, pk=pk)
        serializer = BookSerializer(book, data=request.data)
        if serializer.is_valid():
            serializer.save()
            cache.delete("book_list")
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400)

    def delete(self, request, pk):
        book = get_object_or_404(Book, pk=pk)
        book.delete()
        cache.delete("book_list")
        return Response(status=status.HTTP_204)
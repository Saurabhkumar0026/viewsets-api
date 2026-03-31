from django.shortcuts import render
from .models import Student
from .serializers import Stu_serializers
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import status
from django.http import Http404
from rest_framework import viewsets
from django.shortcuts import get_object_or_404



# Create your views here.
class UserViewSet(viewsets.ViewSet):
    """
    Example empty viewset demonstrating the standard
    actions that will be handled by a router class.

    If you're using format suffixes, make sure to also include
    the `format=None` keyword argument for each action.
    """

    def list(self, request):
        data = Student.objects.all()
        serializer = Stu_serializers(data, many=True)
        return Response(serializer.data)

    def create(self, request):
        serializer = Stu_serializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def get_object(self, pk):
        try:
            return Student.objects.get(pk=pk)
        except Student.DoesNotExist:
            raise Http404
        
    def retrieve(self, request, pk=None):
        data = self.get_object(pk)
        serializer = Stu_serializers(data)
        return Response(serializer.data)


    def update(self, request, pk=None):
        data = self.get_object(pk)
        serializer = Stu_serializers(data, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def partial_update(self, request, pk=None):
        data = self.get_object(pk)
        serializer = Stu_serializers(data, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def destroy(self, request, pk=None):
        data = self.get_object(pk)
        data.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


from app.models import Student
from rest_framework import serializers


class Stu_serializers(serializers.Serializer):
    Name=serializers.CharField(max_length=20)
    Age=serializers.IntegerField()
    Email=serializers.EmailField()
    Contact=serializers.IntegerField()

    def create(self, validated_data):
        return Student.objects.create(**validated_data)
    
    def update(self, instance, validated_data):
        instance.Name = validated_data.get('Name', instance.Name)
        instance.Age = validated_data.get('Age', instance.Age)
        instance.Email = validated_data.get('Email', instance.Email)
        instance.Contact = validated_data.get('Contact', instance.Contact)
        instance.save()
        return instance
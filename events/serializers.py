from rest_framework import serializers

from .models import Category, Event


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description']


class EventSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)

    class Meta:
        model = Event
        fields = [
            'id',
            'title',
            'date',
            'location',
            'description',
            'image',
            'category',
            'category_name',
            'created_by',
            'created_at',
        ]
        read_only_fields = ['created_by', 'created_at']

"""Serializers for converting news application models into API data."""
from rest_framework import serializers
from .models import Article


class ArticleSerializer(serializers.ModelSerializer):
    """
    Serializer for article model.
    """

    class Meta:
        model = Article
        fields = '__all__'

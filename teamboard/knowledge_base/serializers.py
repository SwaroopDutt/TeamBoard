from rest_framework import serializers
from .models import APIKey, Query


class APIKeySerializer(serializers.ModelSerializer):
    class Meta:
        model = APIKey
        fields = ['id', 'question', 'answer', 'category']


class QueryResultSerializer(serializers.Serializer):
    search = serializers.CharField()
    result_count = serializers.IntegerField()
    results = APIKeySerializer(many=True)


class KBSummarySerializer(serializers.Serializer):
    total_queries = serializers.IntegerField()
    unique_companies = serializers.IntegerField()
    top_5_search_terms = serializers.ListField(child=serializers.DictField())

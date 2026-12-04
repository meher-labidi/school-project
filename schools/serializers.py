from rest_framework import serializers
from .models import School, SchoolDocument

class SchoolDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = SchoolDocument
        fields = ("id", "file", "uploaded_at")
        read_only_fields = ("uploaded_at",)

class SchoolSerializer(serializers.ModelSerializer):
    documents = SchoolDocumentSerializer(many=True, read_only=True)

    class Meta:
        model = School
        fields = ("id", "name", "address", "student_count", "created_at", "documents")
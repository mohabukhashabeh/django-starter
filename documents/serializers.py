from rest_framework import serializers
from .models import Document, DocumentStatusHistory


class DocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields = ['id', 'title', 'document_type', 'priority', 'description', 'file', 'status', 'created_at']
        read_only_fields = ['id', 'status', 'created_at']
    
    def validate_file(self, value):
        if value.size > 5 * 1024 * 1024:  # 5MB
            raise serializers.ValidationError("File size cannot exceed 5MB")
        return value


class DocumentStatusSerializer(serializers.ModelSerializer):
    status_history = serializers.SerializerMethodField()
    
    class Meta:
        model = Document
        fields = ['id', 'title', 'status', 'created_at', 'updated_at', 'status_history']
    
    def get_status_history(self, obj):
        history = obj.status_history.all()[:5]  # Last 5 status changes
        return [
            {
                'status': h.status,
                'comment': h.comment,
                'changed_at': h.changed_at,
                'changed_by': h.changed_by
            }
            for h in history
        ]


class AdminDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields = ['id', 'title', 'document_type', 'priority', 'status', 'created_at', 'updated_at']

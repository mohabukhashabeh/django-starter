from django.contrib import admin
from .models import Document, DocumentStatusHistory


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ['title', 'document_type', 'priority', 'status', 'created_at']
    list_filter = ['document_type', 'priority', 'status', 'created_at']
    search_fields = ['title', 'description']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(DocumentStatusHistory)
class DocumentStatusHistoryAdmin(admin.ModelAdmin):
    list_display = ['document', 'status', 'changed_by', 'changed_at']
    list_filter = ['status', 'changed_at']
    readonly_fields = ['changed_at']

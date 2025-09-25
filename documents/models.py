from django.db import models
from django.core.validators import FileExtensionValidator
import uuid
import os


def upload_to(instance, filename):
    """Generate unique filename for uploaded files."""
    ext = filename.split('.')[-1]
    filename = f"{uuid.uuid4()}.{ext}"
    return os.path.join('documents', filename)


class Document(models.Model):
    DOCUMENT_TYPES = [
        ('Contract', 'Contract'),
        ('Invoice', 'Invoice'),
        ('Report', 'Report'),
        ('Legal', 'Legal'),
    ]
    
    PRIORITY_LEVELS = [
        ('Low', 'Low'),
        ('Medium', 'Medium'),
        ('High', 'High'),
        ('Critical', 'Critical'),
    ]
    
    STATUS_CHOICES = [
        ('Draft', 'Draft'),
        ('Pending', 'Pending'),
        ('Under Review', 'Under Review'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]
    
    title = models.CharField(max_length=100, unique=True)
    document_type = models.CharField(max_length=20, choices=DOCUMENT_TYPES)
    priority = models.CharField(max_length=10, choices=PRIORITY_LEVELS)
    description = models.TextField(max_length=500, blank=True)
    file = models.FileField(
        upload_to=upload_to,
        validators=[FileExtensionValidator(allowed_extensions=['pdf', 'docx'])]
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Draft')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title


class DocumentStatusHistory(models.Model):
    document = models.ForeignKey(Document, on_delete=models.CASCADE, related_name='status_history')
    status = models.CharField(max_length=20, choices=Document.STATUS_CHOICES)
    comment = models.TextField(blank=True)
    changed_at = models.DateTimeField(auto_now_add=True)
    changed_by = models.CharField(max_length=100, default='System')
    
    class Meta:
        ordering = ['-changed_at']
    
    def __str__(self):
        return f"{self.document.title} - {self.status}"

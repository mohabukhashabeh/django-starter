from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Document, DocumentStatusHistory


class DocumentModelTest(TestCase):
    def test_document_creation(self):
        """Test that a document can be created"""
        document = Document.objects.create(
            title="Test Document",
            document_type="Contract",
            priority="High",
            description="Test description"
        )
        self.assertEqual(document.title, "Test Document")
        self.assertEqual(document.status, "Draft")


class DocumentAPITest(APITestCase):
    def test_create_document(self):
        """Test document creation via API"""
        url = reverse('document-create')
        data = {
            'title': 'Test Document',
            'document_type': 'Contract',
            'priority': 'High',
            'description': 'Test description'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Document.objects.count(), 1)

from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404
from django.db.models import Count
from .models import Document, DocumentStatusHistory
from .serializers import DocumentSerializer, DocumentStatusSerializer, AdminDocumentSerializer
import os


class DocumentCreateView(APIView):
    permission_classes = [AllowAny]
    
    def post(self, request):
        serializer = DocumentSerializer(data=request.data)
        if serializer.is_valid():
            document = serializer.save()
            # Create initial status history
            DocumentStatusHistory.objects.create(
                document=document,
                status=document.status,
                comment='Document created',
                changed_by='System'
            )
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DocumentStatusView(APIView):
    permission_classes = [AllowAny]
    
    def get(self, request, pk):
        try:
            document = Document.objects.get(pk=pk)
            serializer = DocumentStatusSerializer(document)
            return Response(serializer.data)
        except Document.DoesNotExist:
            return Response({'error': 'Document not found'}, status=status.HTTP_404_NOT_FOUND)


class AdminDocumentListView(APIView):
    permission_classes = [AllowAny]  # You'll implement admin header validation
    
    def get(self, request):
        # TODO: Implement admin header validation
        # if request.headers.get('X-ADMIN') != '1':
        #     return Response({'error': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
        
        documents = Document.objects.all()
        
        # Filtering
        document_type = request.query_params.get('type')
        status_filter = request.query_params.get('status')
        
        if document_type:
            documents = documents.filter(document_type=document_type)
        if status_filter:
            documents = documents.filter(status=status_filter)
        
        # Pagination
        page = int(request.query_params.get('page', 1))
        page_size = 10
        start = (page - 1) * page_size
        end = start + page_size
        
        documents_page = documents[start:end]
        serializer = AdminDocumentSerializer(documents_page, many=True)
        
        return Response({
            'results': serializer.data,
            'count': documents.count(),
            'page': page,
            'page_size': page_size
        })


class AdminDocumentStatusUpdateView(APIView):
    permission_classes = [AllowAny]  # You'll implement admin header validation
    
    def put(self, request, pk):
        # TODO: Implement admin header validation
        # if request.headers.get('X-ADMIN') != '1':
        #     return Response({'error': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
        
        try:
            document = Document.objects.get(pk=pk)
            new_status = request.data.get('status')
            comment = request.data.get('comment', '')
            
            if new_status not in [choice[0] for choice in Document.STATUS_CHOICES]:
                return Response({'error': 'Invalid status'}, status=status.HTTP_400_BAD_REQUEST)
            
            # Update document status
            document.status = new_status
            document.save()
            
            # Create status history
            DocumentStatusHistory.objects.create(
                document=document,
                status=new_status,
                comment=comment,
                changed_by='Admin'
            )
            
            serializer = DocumentStatusSerializer(document)
            return Response(serializer.data)
        except Document.DoesNotExist:
            return Response({'error': 'Document not found'}, status=status.HTTP_404_NOT_FOUND)


class AdminDocumentDownloadView(APIView):
    permission_classes = [AllowAny]  # You'll implement admin header validation
    
    def get(self, request, pk):
        # TODO: Implement admin header validation
        # if request.headers.get('X-ADMIN') != '1':
        #     return Response({'error': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
        
        try:
            document = Document.objects.get(pk=pk)
            if not document.file:
                return Response({'error': 'File not found'}, status=status.HTTP_404_NOT_FOUND)
            
            response = HttpResponse(document.file.read(), content_type='application/octet-stream')
            response['Content-Disposition'] = f'attachment; filename="{document.title}"'
            return response
        except Document.DoesNotExist:
            return Response({'error': 'Document not found'}, status=status.HTTP_404_NOT_FOUND)


class AdminAnalyticsView(APIView):
    permission_classes = [AllowAny]  # You'll implement admin header validation
    
    def get(self, request):
        # TODO: Implement admin header validation
        # if request.headers.get('X-ADMIN') != '1':
        #     return Response({'error': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
        
        # Basic analytics
        total_documents = Document.objects.count()
        
        documents_by_type = Document.objects.values('document_type').annotate(count=Count('id'))
        documents_by_status = Document.objects.values('status').annotate(count=Count('id'))
        
        return Response({
            'total_documents': total_documents,
            'documents_by_type': list(documents_by_type),
            'documents_by_status': list(documents_by_status)
        })

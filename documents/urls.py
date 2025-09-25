from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Create router for ViewSets (if using ViewSets)
# router = DefaultRouter()
# router.register(r'documents', views.DocumentViewSet)

urlpatterns = [
    # User endpoints
    path('documents/', views.DocumentCreateView.as_view(), name='document-create'),
    path('documents/<int:pk>/status/', views.DocumentStatusView.as_view(), name='document-status'),
    
    # Admin endpoints
    path('admin/documents/', views.AdminDocumentListView.as_view(), name='admin-document-list'),
    path('admin/documents/<int:pk>/status/', views.AdminDocumentStatusUpdateView.as_view(), name='admin-document-status-update'),
    path('admin/documents/<int:pk>/download/', views.AdminDocumentDownloadView.as_view(), name='admin-document-download'),
    path('admin/analytics/', views.AdminAnalyticsView.as_view(), name='admin-analytics'),
]

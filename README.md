# Django Document Management API - Starter

A pre-configured Django starter repository for the Sitech technical assessment. Focus on implementing core functionality rather than project setup.

## Quick Start

```bash
# Clone and setup
git clone https://github.com/mohabukhashabeh/django-starter.git
cd django-starter
chmod +x setup.sh
./setup.sh

# Start development
source venv/bin/activate
python manage.py runserver
```

API available at: `http://localhost:8000/api/`

## What's Pre-configured

- ✅ Django + DRF project structure
- ✅ Document models with status tracking
- ✅ Basic API endpoints (6 total)
- ✅ File upload handling (PDF/DOCX, 5MB max)
- ✅ Admin interface
- ✅ CORS headers
- ✅ SQLite database

## What You Need to Implement

### Core Tasks
1. **Admin Header Validation** - Check `X-ADMIN: 1` header
2. **Complete API Logic** - Enhance basic view structure
3. **Error Handling** - Proper HTTP status codes
4. **Status Transitions** - Business logic validation
5. **File Validation** - Enhanced type/size checking
6. **Query Optimization** - Efficient database queries

### API Endpoints
- `POST /api/documents/` - Create document
- `GET /api/documents/{id}/status/` - Check status
- `GET /api/admin/documents/` - List documents (admin)
- `PUT /api/admin/documents/{id}/status/` - Update status (admin)
- `GET /api/admin/documents/{id}/download/` - Download file (admin)
- `GET /api/admin/analytics/` - Analytics (admin)

## Testing
- Postman/curl for API testing
- Django admin at `/admin/`
- Run tests: `python manage.py test`

**Time Limit**: 1 hour (30 minutes extra max)  
**Goal**: Demonstrate senior Python development skills through clean, efficient code
# django-starter

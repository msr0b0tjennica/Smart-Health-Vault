# Record Management Service - Testing Guide

## Quick Start

### 1. Start the Record Service
```bash
python test_record_service.py
```

### 2. Access API Documentation
- **API Docs**: http://localhost:8001/docs
- **Health Check**: http://localhost:8001/health

## API Endpoints Testing

### 1. Health Check
```bash
curl http://localhost:8001/health
```

### 2. Create a Record Manually
```bash
curl -X POST "http://localhost:8001/records/" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Test Record",
    "content": "This is a test record content",
    "record_type": "text",
    "user_id": "user123"
  }'
```

### 3. Upload a File
```bash
curl -X POST "http://localhost:8001/records/upload" \
  -F "file=@your_file.txt" \
  -F "title=Uploaded File" \
  -F "user_id=user123"
```

### 4. Get All Records
```bash
curl http://localhost:8001/records/
```

### 5. Search Records
```bash
curl -X POST "http://localhost:8001/records/search" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "test",
    "user_id": "user123"
  }'
```

### 6. Get Statistics
```bash
curl http://localhost:8001/records/stats/overview
```

## File Types Supported

### Text Files
- `.txt`, `.md`, `.py`, `.js`, `.html`, `.css`, `.json`, `.xml`

### PDF Files
- `.pdf` (requires PyPDF2)

### Image Files
- `.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.tiff`, `.webp`
- OCR text extraction (requires pytesseract and Tesseract)

## Testing with Sample Files

Create test files in your project directory:

### 1. Create a test text file
```bash
echo "This is a sample text file for testing" > sample.txt
```

### 2. Upload via API
```bash
curl -X POST "http://localhost:8001/records/upload" \
  -F "file=@sample.txt" \
  -F "title=Sample Text File" \
  -F "user_id=testuser"
```

## Database

- SQLite database (`records.db`) is created automatically
- Records are stored with full metadata
- Search functionality works on title and content

## Troubleshooting

### Common Issues:
1. **Import Errors**: Ensure all dependencies are installed
2. **Port Conflicts**: Change port in test_record_service.py if needed
3. **File Upload Issues**: Check file permissions and upload directory

### Dependencies Check:
```bash
pip list | grep -E "(fastapi|uvicorn|pydantic|PyPDF2|Pillow|pytesseract)"
```

## Next Steps

1. Test basic CRUD operations
2. Upload different file types
3. Test search functionality
4. Verify database persistence
5. Test with multiple users

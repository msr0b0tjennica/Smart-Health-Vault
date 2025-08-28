# Record Management Service

A FastAPI-based microservice for managing records (PDF, text, and image files) that integrates with the existing User Service.

## Features

- **Upload & Process Files**: Support for PDF, text, and image files
- **Text Extraction**: OCR for images, text extraction from PDFs
- **CRUD Operations**: Create, read, update, delete records
- **Search Functionality**: Search records by content and metadata
- **SQLite Database**: Lightweight database for record storage
- **RESTful API**: FastAPI-based REST endpoints

## API Endpoints

### Records Management
- `POST /records/` - Create a new record
- `POST /records/upload` - Upload and process a file
- `GET /records/` - Get all records (with optional filters)
- `GET /records/{record_id}` - Get a specific record
- `PUT /records/{record_id}` - Update a record
- `DELETE /records/{record_id}` - Delete a record
- `POST /records/search` - Search records
- `GET /records/stats/overview` - Get record statistics

### Health Check
- `GET /` - Root endpoint
- `GET /health` - Health check endpoint

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. For OCR functionality, install Tesseract:
   - Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki
   - Linux: `sudo apt-get install tesseract-ocr`
   - macOS: `brew install tesseract`

## Usage

The Record Service runs on port 8001 alongside the User Service (port 5000) when you run the main application:

```bash
python run.py
```

## Supported File Types

- **PDF**: `.pdf`
- **Text**: `.txt`, `.md`, `.py`, `.js`, `.html`, `.css`, `.json`, `.xml`
- **Images**: `.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.tiff`, `.webp`

## Database Schema

Records are stored with the following fields:
- `record_id`: Unique identifier
- `title`: Record title
- `content`: Extracted text content
- `record_type`: Type (pdf, text, image)
- `file_path`: Path to original file
- `user_id`: Associated user ID
- `created_at`: Creation timestamp
- `updated_at`: Last update timestamp
- `metadata`: Additional file metadata

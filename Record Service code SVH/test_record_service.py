# test_record_service.py - Standalone test for Record Service

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "Record Service code SVH"))

from app.record_app import record_app
import uvicorn

if __name__ == "__main__":
    print("Starting Record Service on http://localhost:8001")
    print("API Documentation: http://localhost:8001/docs")
    uvicorn.run(record_app, host="0.0.0.0", port=8001, reload=True)

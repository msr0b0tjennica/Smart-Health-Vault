# Doctor Service (SVH)

FastAPI microservice for doctor discovery, availability, bookings, and in-consult artifacts.

## Run

```bash
python run.py
```

Docs: http://127.0.0.1:8003/docs

## Endpoints (stubs)
- POST /doctors
- GET  /doctors/{doctor_id}
- PUT  /doctors/{doctor_id}
- DELETE /doctors/{doctor_id}
- GET  /doctors?specialty=&location=&language=&q=
- GET  /doctors/{doctor_id}/availability
- PUT  /doctors/{doctor_id}/availability
- POST /doctors/{doctor_id}/bookings
- GET  /doctors/{doctor_id}/bookings
- POST /doctors/{doctor_id}/notes
- GET  /doctors/{doctor_id}/notes
- POST /doctors/{doctor_id}/prescriptions
- GET  /doctors/{doctor_id}/prescriptions
- POST /doctors/{doctor_id}/lab-orders
- GET  /doctors/{doctor_id}/lab-orders

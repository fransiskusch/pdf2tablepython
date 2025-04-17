from fastapi import FastAPI, Request, HTTPException
from dotenv import load_dotenv
import os

# Load .env kalau jalan lokal
load_dotenv()

# Ambil API_KEY dari environment variables
API_KEY = os.getenv("API_KEY")

app = FastAPI()

# Middleware untuk verifikasi API Key di setiap request
@app.middleware("http")
async def verify_api_key(request: Request, call_next):
    # Ambil API Key dari header request
    request_api_key = request.headers.get("X-API-Key")
    
    # Kalau tidak ada API Key atau salah
    if not request_api_key or request_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid or missing API Key")
    
    # Kalau valid, lanjutkan request
    response = await call_next(request)
    return response

# Contoh endpoint
@app.get("/")
async def home():
    return {"message": "Hello! You have accessed a protected API."}

# Contoh endpoint lain (optional)
@app.post("/process-pdf/")
async def process_pdf():
    # Nanti di sini kamu panggil service buat baca/olah PDF
    return {"message": "PDF processing started."}
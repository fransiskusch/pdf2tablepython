from fastapi import FastAPI, Request, HTTPException, UploadFile, File
from dotenv import load_dotenv
import os, hmac, hashlib, time
from services.pdf_reader import read_pdf
from services.transformer import transform_dataframe

load_dotenv()
app = FastAPI()

API_KEYS = os.getenv("API_KEYS").split(",")  # bisa support banyak key kalau mau
API_SECRET = os.getenv("API_SECRET")
SIGNATURE_EXPIRY = int(os.getenv("API_SIGNATURE_EXPIRY", 300))

def verify_signature(request: Request):
    api_key = request.headers.get("X-Api-Key")
    timestamp = request.headers.get("X-Timestamp")
    signature = request.headers.get("X-Signature")

    if not api_key or not timestamp or not signature:
        raise HTTPException(status_code=401, detail="Missing signature headers")

    if api_key not in API_KEYS:
        raise HTTPException(status_code=403, detail="Invalid API Key")

    try:
        timestamp_int = int(timestamp)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid timestamp")

    if abs(time.time() - timestamp_int) > SIGNATURE_EXPIRY:
        raise HTTPException(status_code=401, detail="Signature expired")

    message = f"{timestamp}|document.pdf|{api_key}"
    expected_signature = hmac.new(
        API_SECRET.encode(), message.encode(), hashlib.sha256
    ).hexdigest()

    if not hmac.compare_digest(signature, expected_signature):
        raise HTTPException(status_code=403, detail="Invalid signature")


@app.post("/process-pdf/")
async def process_pdf(request: Request, file: UploadFile = File(...)):
    verify_signature(request)
    temp_path = "uploaded_file.pdf"

    try:
        with open(temp_path, "wb") as buffer:
            buffer.write(await file.read())

        df = read_pdf(temp_path)
        transformed_df = transform_dataframe(df)
        os.remove(temp_path)

        return {"result": transformed_df.to_dict(orient="records")}
    except Exception as e:
        if os.path.exists(temp_path):
            os.remove(temp_path)
        raise HTTPException(status_code=500, detail=str(e))

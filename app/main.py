from fastapi import FastAPI, Request, HTTPException, UploadFile, File
from dotenv import load_dotenv
import os
import pandas as pd

# Cek environment, kalau bukan di production, load .env
if os.getenv("ENVIRONMENT") != "production":
    load_dotenv()

# Ambil API_KEY dari environment variables
API_KEY = os.getenv("API_KEY")

app = FastAPI()

# Middleware untuk verifikasi API Key
@app.middleware("http")
async def verify_api_key(request: Request, call_next):
    request_api_key = request.headers.get("X-API-Key")
    
    if not request_api_key or request_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid or missing API Key")
    
    response = await call_next(request)
    return response

# Endpoint home
@app.get("/")
async def home():
    return {"message": "Hello! You have accessed a protected API."}

# Endpoint upload dan proses PDF
@app.post("/process-pdf/")
async def process_pdf(file: UploadFile = File(...)):
    try:
        # Save uploaded file temporarily
        temp_path = "uploaded_file.pdf"
        with open(temp_path, "wb") as buffer:
            buffer.write(await file.read())
        
        # Read and transform the data
        from services.pdf_reader import read_pdf
        from services.transformer import transform_dataframe
        df = read_pdf(temp_path)
        transformed_df = transform_dataframe(df)

        # Clean up
        os.remove(temp_path)

        # Return result
        return {"result": transformed_df.to_dict(orient="records")}

    except Exception as e:
        # Clean up in case of error
        if os.path.exists(temp_path):
            os.remove(temp_path)
        raise HTTPException(status_code=500, detail=str(e))


# Untuk lokal development
if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))  # default ke 8000 kalau tidak ada PORT
    uvicorn.run("app.main:app", host="0.0.0.0", port=port, reload=True)

from fastapi import FastAPI, HTTPException, UploadFile, File
from app.services.pdf_reader import read_pdf
from app.services.transformer import transform_dataframe

import os
import pandas as pd

app = FastAPI()

# Endpoint home
@app.get("/")
async def home():
    return {"message": "Hello! You have accessed an open API."}

# Endpoint upload dan proses PDF
@app.post("/process-pdf/")
async def process_pdf(file: UploadFile = File(...)):
    try:
        temp_path = "uploaded_file.pdf"
        with open(temp_path, "wb") as buffer:
            buffer.write(await file.read())
        
        from services.pdf_reader import read_pdf
        from services.transformer import transform_dataframe
        df = read_pdf(temp_path)
        transformed_df = transform_dataframe(df)

        os.remove(temp_path)
        return {"result": transformed_df.to_dict(orient="records")}

    except Exception as e:
        if os.path.exists(temp_path):
            os.remove(temp_path)
        raise HTTPException(status_code=500, detail=str(e))

# Untuk lokal development
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)

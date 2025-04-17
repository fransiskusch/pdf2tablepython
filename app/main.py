from fastapi import FastAPI, UploadFile, File
import pandas as pd
import shutil
from .services.pdf_reader import read_pdf
from .services.transformer import transform_dataframe

app = FastAPI()

@app.post("/upload-pdf/")
async def upload_pdf(file: UploadFile = File(...)):
    temp_path = f"temp/{file.filename}"
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    df = read_pdf(temp_path)
    result = transform_dataframe(df)

    return {"data": result.to_dict(orient="records")}
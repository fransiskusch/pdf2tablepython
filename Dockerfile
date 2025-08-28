# Gunakan Python image
FROM python:3.11-slim

# Set workdir
WORKDIR /app

# Salin dependensi
COPY requirements.txt .

# Install dependensi
RUN pip install --no-cache-dir -r requirements.txt

# Salin semua source code
COPY . .

# Expose port 9667
EXPOSE 9667

# Jalankan uvicorn
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "9667"]

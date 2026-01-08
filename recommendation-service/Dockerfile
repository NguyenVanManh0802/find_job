# Sử dụng Python 3.9 bản nhẹ
FROM python:3.9-slim

WORKDIR /app

# Copy file requirements và cài đặt thư viện
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY app.py .

# Mở cổng 5000
EXPOSE 5000

# Chạy ứng dụng
CMD ["python", "app.py"]
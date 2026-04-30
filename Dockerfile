# 1. بنقول لدوكر استخدم نسخة بايثون خفيفة
FROM python:3.9-slim

# 2. حدد الفولدر اللي هنشتغل جواه جوه الـ Container
WORKDIR /app

# 3. انسخ ملف المكتبات الأول عشان نسطبها
COPY requirements.txt .

# 4. سطب المكتبات
RUN pip install --no-cache-dir -r requirements.txt

# 5. انسخ كل ملفات مشروعك (الكود والموديل) جوه الـ Container
COPY . .

# 6. افتح بورت 8000 عشان نعرف نكلم الـ API
EXPOSE 8000

# 7. الأمر اللي هيشغل السيرفر أول ما الـ Container يقوم
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
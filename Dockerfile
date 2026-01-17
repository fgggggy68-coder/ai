# Dockerfile للتشغيل على سيرفرات السحابية
FROM python:3.11-slim

# تعيين مجلد العمل
WORKDIR /app

# نسخ الملفات
COPY requirements.txt .
COPY trading_bot.py .

# تثبيت المكتبات
RUN pip install --no-cache-dir -r requirements.txt

# تشغيل البوت
CMD ["python", "trading_bot.py"]

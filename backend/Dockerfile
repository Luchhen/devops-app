# 1. Start from a small Python image
FROM python:3.12-slim

# 2. Work inside /app
WORKDIR /app

# 3. Install the Python libraries
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy our code
COPY app.py .

# 5. Run as a normal user, not root (safer)
RUN useradd app && mkdir /var/log/app && chown app /var/log/app
USER app

# 6. Start the app on port 5000
EXPOSE 5000
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]

FROM python:3.13-slim
WORKDIR /srv
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY rates rates
COPY app.py .
CMD ["flask", "run", "--host", "0.0.0.0", "--port", "8000"]

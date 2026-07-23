FROM python:3.14-slim

#не создает .pyc в контейнере 
ENV PYTHONDONTWRITEBYTECODE=1
#логи в stdout 
ENV PYTHONUNBUFFERED=1

WORKDIR /app 

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt 

COPY app.py .

EXPOSE 8000

HEALTHCHECK CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')" || exit 1

CMD ["uvicorn","app:app","--host","0.0.0.0","--port","8000"]
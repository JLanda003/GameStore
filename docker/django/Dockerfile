FROM python:3.14.3

RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY backend/requirements/base.txt ./
RUN pip install --upgrade pip
RUN pip install --no-cache-dir -r base.txt

COPY backend/ ./

RUN chmod +x /app/wait-for-it.sh

CMD ["./wait-for-it.sh", "db:5432", "--timeout=60", "--", "python", "manage.py", "runserver", "0.0.0.0:8000"]
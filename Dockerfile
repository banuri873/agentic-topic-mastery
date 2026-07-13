# Backend image — shared by the API and the run-worker (different commands in docker-compose).
FROM python:3.12-slim

WORKDIR /app
ENV PYTHONUNBUFFERED=1 PYTHONPATH=/app PIP_NO_CACHE_DIR=1

# System deps kept minimal; psycopg[binary] ships its own libpq.
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY backend ./backend

EXPOSE 5001

# API by default; the worker service overrides this with `python -m backend.worker`.
CMD ["gunicorn", "-k", "uvicorn.workers.UvicornWorker", "-w", "4", "-b", "0.0.0.0:5001", \
     "--timeout", "120", "backend.api.main:app"]

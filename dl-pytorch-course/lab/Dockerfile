FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir --extra-index-url https://download.pytorch.org/whl/cpu -r requirements.txt

COPY dl_lab ./dl_lab
COPY tests ./tests
COPY pytest.ini .

RUN mkdir -p /app/artifacts

ENV PYTHONUNBUFFERED=1
ENV ARTIFACTS_DIR=/app/artifacts

EXPOSE 8000

CMD ["uvicorn", "dl_lab.server:app", "--host", "0.0.0.0", "--port", "8000"]


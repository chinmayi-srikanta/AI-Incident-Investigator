FROM python:3.12-slim
WORKDIR /code
COPY target_service/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY target_service ./target_service
CMD ["uvicorn", "target_service.main:app", "--host", "0.0.0.0", "--port", "8001"]
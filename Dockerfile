# Intentionally broken Dockerfile with multiple issues
FROM python:3.9-slim

WORKDIR /app

RUN useradd -m -u 1000 appuser

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 3000
COPY app.py .
COPY start.sh .
COPY gunicorn.conf.py .

RUN chown -R appuser:appuser /app

RUN mkdir -p /app/logs
RUN chmod 755 /app/logs

HEALTHCHECK --interval=1s --timeout=3s --start-period=1s --retries=3 \
  CMD curl -f http://localhost:8080/health || exit 1

USER appuser

CMD ["./start.sh"]

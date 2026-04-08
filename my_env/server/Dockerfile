FROM python:3.11-slim
WORKDIR /app
RUN pip install uv --no-cache-dir
COPY my_env/server/requirements.txt server/requirements.txt
RUN pip install --no-cache-dir -r server/requirements.txt
COPY . .
RUN pip install --no-cache-dir -e .
EXPOSE 7860
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s \
  CMD curl -f http://localhost:7860/health || exit 1
CMD ["uvicorn", "my_env.server.app:app", "--host", "0.0.0.0", "--port", "7860"]

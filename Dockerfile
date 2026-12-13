FROM python:3.12-slim
WORKDIR /app
COPY app.py index.html ./
RUN useradd --system --uid 10001 portal
USER portal
ENV PYTHONUNBUFFERED=1
EXPOSE 8080
CMD ["python", "app.py"]

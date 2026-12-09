# Образ-машина запуска тестов: Python + зависимости набора.
# Браузер сюда НЕ входит — он живёт в соседнем контейнере Selenium Grid
# (docker-compose), тесты ходят в него через SELENIUM_REMOTE_URL.
FROM python:3.10-slim

WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY pytest.ini ./
COPY pages/ pages/
COPY tests/ tests/
COPY scripts/ scripts/

# Команду прогонa задаёт docker-compose (smoke или полный набор)

FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y curl \
    && curl -fsSL https://download.docker.com/linux/static/stable/x86_64/docker-26.1.4.tgz \
    | tar xzvf - --strip 1 -C /usr/local/bin docker/docker

# Install dependencies first (better caching)
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy only what Zeus actually needs
COPY backend/app ./app
COPY backend/builder ./builder
COPY nginx ./nginx

# (optional but good practice)
ENV PYTHONUNBUFFERED=1

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
FROM python:3.12-alpine3.21

# Create a group and user
RUN addgroup -S appgroup && adduser -S appuser -G appgroup && \ 
    mkdir -p /home/appuser && \
    chown -R appuser:appgroup /home/appuser/

WORKDIR /app

# Install system dependencies and Poetry
# Explicitly upgrade OpenSSL to fix CVE-2025-9230
RUN apk update && \
    apk add --no-cache openssl=3.3.5-r0 build-base perl curl python3-dev musl-dev linux-headers librdkafka-dev && \
    pip install --upgrade pip && \
    curl -sSL https://install.python-poetry.org | POETRY_HOME=/etc/poetry python3 - && \
    ln -s /etc/poetry/bin/poetry /usr/local/bin/poetry && \
    rm -rf /var/cache/apk/*

########################################
# 4) Copy your application code
########################################
COPY ./ /app/

# give ownership of the app directory to our unprivileged user
RUN chown -R appuser:appgroup /app

# switch to non-root
USER appuser

# Install dependencies using Poetry
RUN poetry config virtualenvs.in-project true && \
    poetry install --no-interaction --no-ansi

# Clean up build dependencies after install (back to root)
USER root
RUN apk del build-base python3-dev musl-dev && \
    rm -rf /var/cache/apk/*

# Switch back to appuser
USER appuser

# Expose port 3005
EXPOSE 3000

# run your FastAPI / main entrypoint
CMD ["python", "-m", "main"]
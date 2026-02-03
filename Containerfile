# Use a slim Python image for a smaller attack surface
FROM python:3.9-slim

# Security: Set environment variables to prevent Python from writing .pyc files
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

WORKDIR /app

# Install dependencies first (for caching)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the app code
COPY app/ .

# --- THE OPENSHIFT SECURITY MAGIC ---
# 1. Ensure the /app directory is owned by the root group (0)
# 2. Make the directory readable/writable by the group
# 3. Create a non-root user (1001) for local testing
RUN chgrp -R 0 /app && \
    chmod -R g=u /app && \
    useradd -u 1001 -g 0 -M -s /sbin/nologin globexuser

# Switch to the non-root user
USER 1001

# Expose the non-privileged port
EXPOSE 8080

CMD ["python", "main.py"]

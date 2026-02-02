#!/bin/sh

# Wait for backend to be healthy
echo "Waiting for backend to be healthy..."
BACKEND_URL="${BACKEND_HOST:-http://backend:8080}"

# Retry loop - wait up to 120 seconds for backend
MAX_RETRIES=24
RETRY_INTERVAL=5
retry_count=0

while [ $retry_count -lt $MAX_RETRIES ]; do
    if curl -s "${BACKEND_URL}/healthcheck" > /dev/null 2>&1; then
        echo "Backend is healthy!"
        break
    fi
    retry_count=$((retry_count + 1))
    echo "Backend not ready yet, waiting... (attempt ${retry_count}/${MAX_RETRIES})"
    sleep $RETRY_INTERVAL
done

if [ $retry_count -eq $MAX_RETRIES ]; then
    echo "Warning: Backend did not become healthy in time, but continuing anyway..."
fi

# Generate OpenAPI client
echo "Generating OpenAPI client..."
npm run openapi-ts || echo "Warning: OpenAPI client generation failed, using existing client"

# Start the Next.js dev server
echo "Starting Next.js dev server..."
exec npm run dev

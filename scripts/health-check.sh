
#!/bin/bash

set -u

BACKEND_URL="http://localhost:8000/health"
FRONTEND_URL="http://localhost:8501"

echo "=================================="
echo " LLM Chatbot Health Check"
echo "=================================="

# Check Docker containers
echo ""
echo "[1] Checking Docker containers..."

sudo docker ps --filter "name=llm-backend" \
--filter "name=cloud-llm-frontend"

# Check backend
echo ""
echo "[2] Checking llama.cpp backend..."

if curl -fsS --max-time 10 "$BACKEND_URL"; then
    echo ""
    echo "Backend: HEALTHY"
else
    echo "Backend: NOT RESPONDING"
fi

# Check frontend
echo ""
echo "[3] Checking Streamlit frontend..."

if curl -fsS --max-time 10 -o /dev/null "$FRONTEND_URL"; then
    echo "Frontend: HEALTHY"
else
    echo "Frontend: NOT RESPONDING"
fi

echo ""
echo "=================================="
echo " Health check completed"
echo "=================================="

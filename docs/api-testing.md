
# API Testing

The llama.cpp backend provides an OpenAI-compatible API.

The following tests can be executed from the EC2 terminal.

## 1. Health Check

```bash
curl http://localhost:8000/health
```

Expected response:

```json
{
  "status": "ok"
}
```

## 2. Check Available Models

```bash
curl http://localhost:8000/v1/models
```

This endpoint returns information about the loaded model.

## 3. Chat Completion Test

```bash
curl http://localhost:8000/v1/chat/completions \
-H "Content-Type: application/json" \
-d '{
  "model": "Qwen2-1.5B-Instruct",
  "messages": [
    {
      "role": "user",
      "content": "Explain Docker in simple words."
    }
  ],
  "temperature": 0.7,
  "max_tokens": 120,
  "stream": false
}'
```

Expected result:

A JSON response containing the model-generated answer.

## 4. Check Frontend-to-Backend Communication

```bash
sudo docker exec cloud-llm-frontend \
python -c "import requests; print(requests.get('http://llm-backend:8000/health').json())"
```

Expected response:

```json
{'status': 'ok'}
```

## 5. Inspect Container Logs

Frontend:

```bash
sudo docker logs cloud-llm-frontend
```

Backend:

```bash
sudo docker logs llm-backend
```

## 6. Monitor Resource Usage

```bash
sudo docker stats
```

This command displays CPU and memory usage of running containers.

## Testing Summary

The API tests validate:

- Backend availability.
- Model availability.
- Chat completion functionality.
- Docker network communication.
- Container health and resource usage.

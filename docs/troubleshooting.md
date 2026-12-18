
# Troubleshooting Guide

## 1. Frontend Is Not Accessible

**Problem:** Chatbot page does not open in the browser.

**Checks:**
```bash
sudo docker ps
sudo docker logs cloud-llm-frontend
```

**Possible solutions:**
- Confirm the frontend container is running.
- Verify port 8501 is mapped.
- Check the EC2 security group inbound rules.
- Confirm Streamlit is listening on 0.0.0.0.

## 2. Backend Connection Failed

**Problem:** Frontend cannot connect to llama.cpp.

**Checks:**
```bash
sudo docker network inspect llm-network

sudo docker exec cloud-llm-frontend \
python -c "import requests; print(requests.get('http://llm-backend:8000/health').text)"
```

**Possible solutions:**
- Confirm both containers use llm-network.
- Confirm the backend container is running.
- Verify the backend API is listening on port 8000.
- Check the VLLM_HOST environment variable.

## 3. Model Loading Failed

**Problem:** llama.cpp cannot find or load the GGUF model.

**Checks:**
```bash
ls -lh backend/models/

sudo docker logs llm-backend
```

**Possible solutions:**
- Verify the model file exists.
- Check the model filename and mount path.
- Ensure sufficient RAM and disk space.
- Confirm the model file is not corrupted.

## 4. Backend Health Check Failed

**Check the API:**
```bash
curl http://localhost:8000/health
```

Expected response:
```json
{"status":"ok"}
```

Check backend logs:
```bash
sudo docker logs llm-backend
```

## 5. Container Restart or Startup Issues

```bash
sudo docker ps -a

sudo docker logs cloud-llm-frontend

sudo docker logs llm-backend

sudo docker stats
```

Review the logs before restarting containers.

## 6. Useful Docker Commands

```bash
sudo docker ps
sudo docker ps -a
sudo docker images
sudo docker network ls
sudo docker network inspect llm-network
sudo docker restart cloud-llm-frontend
sudo docker restart llm-backend
```

Note: This deployment uses CPU-based inference with llama.cpp and a Qwen2 GGUF model.

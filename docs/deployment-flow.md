
# Deployment Flow

This document describes the deployment process for the Qwen2 chatbot on AWS EC2.

## Step 1: Prepare AWS Infrastructure

1. Launch an Ubuntu EC2 instance.
2. Configure SSH access.
3. Install Docker Engine.
4. Connect to the EC2 instance using SSH.

## Step 2: Download the Project

```bash
git clone https://github.com/itzkajal/cloud-llm-deployment.git

cd cloud-llm-deployment
```

## Step 3: Download the Model

Create the model directory:

```bash
mkdir -p backend/models
```

Download the Qwen2 GGUF model:

```bash
wget -c \
-O backend/models/qwen2-1_5b-instruct-q4_k_m.gguf \
"https://huggingface.co/Qwen/Qwen2-1.5B-Instruct-GGUF/resolve/main/qwen2-1_5b-instruct-q4_k_m.gguf"
```

## Step 4: Build the Frontend Image

```bash
sudo docker build -t cloud-llm-frontend:latest .
```

## Step 5: Create Docker Network

```bash
sudo docker network create llm-network
```

If it already exists, use the existing network.

## Step 6: Pull the Backend Image

```bash
sudo docker pull ghcr.io/ggml-org/llama.cpp:server
```

## Step 7: Start the Backend

```bash
sudo docker run -d \
--name llm-backend \
--restart unless-stopped \
--network llm-network \
--no-healthcheck \
-p 127.0.0.1:8000:8000 \
-v "$(pwd)/backend/models:/models:ro" \
ghcr.io/ggml-org/llama.cpp:server \
-m /models/qwen2-1_5b-instruct-q4_k_m.gguf \
--host 0.0.0.0 \
--port 8000 \
--ctx-size 2048 \
--threads 2 \
--alias Qwen2-1.5B-Instruct
```

## Step 8: Start the Frontend

```bash
sudo docker run -d \
--name cloud-llm-frontend \
--restart unless-stopped \
--network llm-network \
-p 8501:8501 \
-e VLLM_HOST=http://llm-backend:8000 \
cloud-llm-frontend:latest
```

## Step 9: Verify Deployment

```bash
sudo docker ps
curl http://localhost:8000/health
```

Both containers should be running.

## Step 10: Access the Application

Open the following address:

```text
http://EC2-PUBLIC-IP:8501
```

Replace EC2-PUBLIC-IP with the current public IP of your instance.

## Deployment Notes

- This is a CPU-based deployment.
- The model is downloaded separately and is not stored in GitHub.
- Backend API port 8000 is not publicly exposed.
- Restrict port 8501 to trusted IP addresses unless HTTPS and authentication are configured.

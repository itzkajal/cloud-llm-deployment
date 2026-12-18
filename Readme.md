Cloud-Based Self-Hosted LLM Chatbot on AWS

A self-hosted AI chatbot powered by **Qwen2-1.5B-Instruct**, deployed on **AWS EC2** using Docker, Streamlit, and llama.cpp.

This project demonstrates how to deploy and serve an open-source Large Language Model (LLM) on cloud infrastructure and integrate it with a web-based chatbot interface.

Deployment Note: The current implementation uses CPU-based inference on an AWS `m7i-flex.large` instance. The model is served using llama.cpp with GGUF Q4_K_M quantization. GPU acceleration and vLLM integration are planned as future enhancements.



📌 Project Overview

The application provides an interactive chatbot where users can submit questions and receive AI-generated responses from a self-hosted Qwen model.

The solution is divided into two Dockerized services:

- **Frontend – Streamlit:** Provides the web-based chatbot interface and manages user interactions.
- **Backend – llama.cpp:** Loads and serves the Qwen2-1.5B-Instruct model through an OpenAI-compatible API.

Both services communicate over a custom Docker bridge network, allowing the frontend to access the inference backend without exposing the backend API publicly.

Key Features

- Self-hosted open-source LLM deployment.
- Interactive chatbot interface built with Streamlit.
- Quantized Qwen2-1.5B-Instruct model.
- llama.cpp inference server.
- Docker-based frontend and backend deployment.
- Custom Docker bridge network for service communication.
- OpenAI-compatible Chat Completions API.
- Deployment on AWS EC2 infrastructure.

---

🏗️ System Architecture

The application follows a containerized frontend-backend architecture deployed on AWS EC2.

Architecture Diagram

flowchart TB
    U(["User / Web Browser"])

    subgraph AWS["AWS Cloud Infrastructure"]
        subgraph EC2["Amazon EC2 - m7i-flex.large"]
            subgraph FRONTEND["Frontend Container"]
                S["Streamlit Application<br/>Python :8501"]
            end

            subgraph NETWORK["Docker Bridge Network: llm-network"]
                API["llama.cpp Inference Server<br/>API :8000"]
                MODEL[("Qwen2-1.5B-Instruct<br/>GGUF Q4_K_M Model")]
            end

            S -->|"HTTP API Request"| API
            API -->|"Model Inference"| MODEL
            MODEL -->|"Generated Response"| API
            API -->|"API Response"| S
        end
    end

    U -->|"HTTP :8501"| S
    S -->|"Chat Response"| U

    style AWS fill:#e8f1ff,stroke:#3973ac
    style EC2 fill:#f0f5ff,stroke:#3973ac
    style FRONTEND fill:#e9f7ef,stroke:#25834a
    style NETWORK fill:#fff5e6,stroke:#c78b2a


Request Processing Flow

1. The user opens the Streamlit chatbot through a web browser.
2. The user enters a question in the chat interface.
3. Streamlit sends the conversation request to the llama.cpp inference API.
4. The inference server processes the request using the loaded Qwen2 model.
5. The model generates an AI response.
6. llama.cpp returns the generated response through the API.
7. Streamlit displays the response in the chatbot interface.

---

🛠️ Technology Stack

| Category | Technology |
|---|---|
| Cloud Platform | AWS |
| Compute | Amazon EC2 – m7i-flex.large |
| Operating System | Ubuntu |
| Frontend | Python, Streamlit |
| Large Language Model | Qwen2-1.5B-Instruct |
| Model Format | GGUF |
| Quantization | Q4_K_M |
| Inference Engine | llama.cpp |
| Containerization | Docker |
| Networking | Docker Bridge Network |
| API | OpenAI-compatible Chat Completions API |
| Version Control | Git, GitHub |

---

📂 Project Structure


cloud-llm-deployment/
│
├── app.py                  # Streamlit chatbot application
├── Dockerfile              # Frontend Docker image configuration
├── entrypoint.sh           # Frontend container startup script
├── requirements.txt        # Python dependencies
│
├── .dockerignore           # Docker build exclusions
├── .gitignore              # Git exclusions
├── .env.example            # Example environment configuration
├── README.md               # Project documentation
│
├── backend/
│   └── models/
│       └── qwen2-1_5b-instruct-q4_k_m.gguf
│
└── docs/
    └── screenshots/        # Project screenshots


Note: The GGUF model is downloaded separately during deployment and intentionally excluded from GitHub because of its large file size.



🤖 Model Information

| Parameter | Details |
|---|---|
| Model | Qwen2-1.5B-Instruct |
| Model Repository | [Hugging Face – Qwen2 GGUF](https://huggingface.co/Qwen/Qwen2-1.5B-Instruct-GGUF) |
| Model File | `qwen2-1_5b-instruct-q4_k_m.gguf` |
| Format | GGUF |
| Quantization | Q4_K_M |
| Approximate Size | 940 MiB |
| Configured Context Length | 2048 tokens |

Refer to the original model repository for its license and usage conditions.



☁️ AWS Deployment Configuration

The application is deployed on an Amazon EC2 instance in the Frankfurt region.

| Configuration | Value |
|---|---|
| Cloud Provider | AWS |
| Region | eu-central-1 (Frankfurt) |
| EC2 Instance Type | m7i-flex.large |
| vCPUs | 2 |
| Memory | 8 GiB |
| Root Storage | 50 GiB EBS |
| Frontend Port | 8501 |
| Backend Port | 8000 |
| Inference Mode | CPU-based |

Network Configuration

- The Streamlit frontend is accessible through port `8501`.
- The llama.cpp backend listens on port `8000`.
- The backend is bound to `127.0.0.1:8000` on the EC2 host.
- The frontend communicates with the backend using Docker's internal DNS name: `llm-backend`.
- Backend port `8000` is not exposed publicly.



⚙️ Prerequisites

Before deployment, ensure you have:

- An AWS account.
- An Ubuntu-based EC2 instance.
- Docker Engine installed and running.
- Git installed.
- Internet connectivity for downloading the model.
- Sufficient RAM and disk space for model inference.



🚀 Deployment Guide

The following steps describe how to deploy the application on an Ubuntu EC2 instance.

1. Clone the GitHub Repository

git clone https://github.com/itzkajal/cloud-llm-deployment.git

cd cloud-llm-deployment


2. Download the Qwen2 Model

Create the model directory:

mkdir -p backend/models


Download the quantized GGUF model:

wget -c \
  -O backend/models/qwen2-1_5b-instruct-q4_k_m.gguf \
  "https://huggingface.co/Qwen/Qwen2-1.5B-Instruct-GGUF/resolve/main/qwen2-1_5b-instruct-q4_k_m.gguf"


3. Create the Docker Network

Create a custom bridge network for frontend-backend communication:

sudo docker network create llm-network

If the network already exists, reuse it.


4. Build the Frontend Docker Image

sudo docker build -t cloud-llm-frontend:latest .


5. Pull the llama.cpp Server Image

sudo docker pull ghcr.io/ggml-org/llama.cpp:server


6. Deploy the LLM Backend

Run the llama.cpp inference server:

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

Backend configuration:

- Loads the Qwen2 GGUF model.
- Starts the llama.cpp inference server.
- Enables API access on port `8000` inside the Docker network.
- Uses two CPU threads.
- Configures a context length of 2048 tokens.

7. Deploy the Streamlit Frontend

Run the frontend container:

sudo docker run -d \
  --name cloud-llm-frontend \
  --restart unless-stopped \
  --network llm-network \
  -p 8501:8501 \
  -e VLLM_HOST=http://llm-backend:8000 \
  cloud-llm-frontend:latest


8. Verify Running Containers


sudo docker ps

Both containers should appear in the running container list:

- `cloud-llm-frontend`
- `llm-backend`

9. Access the Chatbot

Open the following URL in your web browser:

http://<EC2-PUBLIC-IP>:8501

Replace `<EC2-PUBLIC-IP>` with your EC2 instance's public IP address.

Important: Disable mock responses in the Streamlit sidebar to interact with the actual Qwen model.



🔌 API Testing

The llama.cpp backend provides an OpenAI-compatible API.

### 1. Check Backend Health

curl http://localhost:8000/health


Expected response:

{
  "status": "ok"
}


### 2. List Available Models


curl http://localhost:8000/v1/models


### 3. Generate an AI Response

Send a Chat Completions request:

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

The API returns a JSON response containing the generated AI output.

---

🐳 Docker Management Commands

Useful commands for managing and monitoring the deployment:

| Task | Command |
|---|---|
| List running containers | `sudo docker ps` |
| View all containers | `sudo docker ps -a` |
| Frontend logs | `sudo docker logs -f cloud-llm-frontend` |
| Backend logs | `sudo docker logs -f llm-backend` |
| Monitor resource usage | `sudo docker stats` |
| Check backend health | `curl http://localhost:8000/health` |
| List Docker networks | `sudo docker network ls` |
| Inspect Docker network | `sudo docker network inspect llm-network` |

---

📊 Performance Observation

During one test on the AWS `m7i-flex.large` instance:

| Metric | Observed Value |
|---|---|
| Model | Qwen2-1.5B-Instruct Q4_K_M |
| Generated Tokens | 106 |
| Generation Speed | Approximately 9.42 tokens/second |
| Backend Memory Usage After Startup | Approximately 1.05 GiB |

> These values represent observations from a single test and are not guaranteed performance benchmarks. Actual performance may vary depending on the workload and infrastructure.

---

🔐 Security Considerations

The following security practices are important for this deployment:

- Keep the backend inference API private.
- Do not expose port `8000` publicly.
- Restrict SSH access to trusted IP addresses.
- Use HTTPS and authentication before making the chatbot publicly accessible.
- Never commit AWS credentials, private keys, or `.env` files to GitHub.
- Exclude large downloaded model files from version control.
- Review EC2 security group rules regularly.

---

🚧 Future Enhancements

Potential improvements planned for future versions:

- Deploy on GPU-enabled AWS EC2 instances.
- Integrate NVIDIA GPU acceleration and vLLM.
- Configure HTTPS using Nginx and TLS certificates.
- Implement user authentication and authorization.
- Add conversation history persistence.
- Integrate monitoring using Prometheus and Grafana.
- Implement CI/CD automation using GitHub Actions.
- Add support for model selection and configuration.

---

🎓 Learning Outcomes

Through this project, I gained practical experience in:

- Deploying cloud applications on AWS EC2.
- Containerizing Python applications using Docker.
- Running and serving open-source Large Language Models.
- Understanding GGUF model formats and quantization.
- Configuring an LLM inference server using llama.cpp.
- Connecting frontend and backend containers using Docker networking.
- Integrating applications with REST APIs.
- Testing API endpoints and troubleshooting deployment issues.
- Monitoring Docker containers and resource utilization.
- Deploying a self-hosted AI application on cloud infrastructure.


⭐ If you find this project useful, feel free to explore the repository and connect with me!

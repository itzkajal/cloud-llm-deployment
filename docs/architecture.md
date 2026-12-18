
System Architecture

Overview

This project deploys a self-hosted Qwen2-1.5B-Instruct chatbot on AWS EC2.

The application uses a two-container architecture:

1. Frontend: Streamlit application.
2. Backend: llama.cpp inference server.

Both containers communicate through a custom Docker bridge network.


Architecture Diagram

flowchart TB
    A[User Browser]
    B[AWS EC2 Instance]
    C[Streamlit Frontend]
    D[Docker Bridge Network]
    E[llama.cpp Backend]
    F[Qwen2 GGUF Model]

    A -->|HTTP Port 8501| B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> E
    E --> C
    C --> A



Components

### AWS EC2
Hosts the application and Docker containers.

### Streamlit Frontend
Provides the chatbot interface and accepts user prompts.

### Docker Bridge Network
Allows the frontend and backend containers to communicate using container names.

### llama.cpp
Loads the quantized model and exposes an OpenAI-compatible API.

### Qwen2 Model
Generates responses using the Qwen2-1.5B-Instruct GGUF Q4_K_M model.



Request Flow

1. User opens the chatbot in a browser.
2. User enters a prompt.
3. Streamlit sends an API request to llama.cpp.
4. llama.cpp processes the prompt using Qwen2.
5. The model generates a response.
6. The backend returns the response.
7. Streamlit displays the response.



Network Configuration

| Component | Port |
|---|---:|
| Streamlit | 8501 |
| llama.cpp API | 8000 |

The backend is bound to localhost on the EC2 host. It is not intended to be publicly accessible.



Deployment Configuration

- Cloud: AWS
- Compute: EC2 m7i-flex.large
- Inference: CPU-based
- Model format: GGUF
- Quantization: Q4_K_M
- Inference engine: llama.cpp
- Containerization: Docker

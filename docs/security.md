
# Security Considerations

Security is important when deploying AI applications on cloud infrastructure.

## 1. AWS Security Groups

Recommended inbound access:

| Port | Purpose | Access |
|---|---|---|
| 22 | SSH | Trusted IP only |
| 8501 | Streamlit | Trusted IP only |
| 8000 | Backend API | Do not expose publicly |

## 2. Protect Credentials

- Never upload AWS access keys to GitHub.
- Never commit private SSH keys.
- Keep environment files out of version control.
- Use IAM roles where AWS permissions are required.

## 3. Backend API Protection

The llama.cpp backend should remain private.

The current deployment binds port 8000 to:

```text
127.0.0.1:8000
```

The frontend accesses the backend through the Docker network.

## 4. Container Security

- Use trusted Docker images.
- Avoid running unnecessary services.
- Keep Docker images updated.
- Review container logs.
- Avoid exposing internal backend ports.

## 5. Public Access

Before making the chatbot publicly accessible:

- Configure HTTPS.
- Add user authentication.
- Restrict access where possible.
- Consider rate limiting.
- Monitor application activity.

## 6. Model Files

Large GGUF model files are downloaded separately.

They should not be committed to GitHub unnecessarily.

## Security Disclaimer

This project is a learning and demonstration deployment. Additional security controls are required before production use.

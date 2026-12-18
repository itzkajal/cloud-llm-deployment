
import os
import json
import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

VLLM_HOST = os.getenv("VLLM_HOST", "http://localhost:8000").rstrip("/")

st.set_page_config(page_title="Cloud LLM Chatbot", page_icon="🤖")

st.title("Cloud GPU-Based LLM Chatbot")
st.write("Chat with an LLM deployed using vLLM.")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar settings
st.sidebar.header("Settings")

use_mock = st.sidebar.checkbox(
    "Use mock responses",
    value=True
)

temperature = st.sidebar.slider(
    "Temperature",
    0.0, 1.0, 0.7
)

top_p = st.sidebar.slider(
    "Top-P",
    0.0, 1.0, 0.9
)

max_tokens = st.sidebar.number_input(
    "Maximum output tokens",
    min_value=1,
    max_value=4096,
    value=512
)

st.sidebar.write("vLLM Host:")
st.sidebar.code(VLLM_HOST)

# Check vLLM health
if st.sidebar.button("Check vLLM Health"):
    try:
        response = requests.get(
            f"{VLLM_HOST}/health",
            timeout=5
        )

        if response.status_code == 200:
            st.sidebar.success("vLLM server is healthy.")
        else:
            st.sidebar.error(
                f"Health check failed: HTTP {response.status_code}"
            )

    except requests.RequestException as error:
        st.sidebar.error(f"Cannot connect to vLLM: {error}")

# Get available models
model_name = "Qwen/Qwen2-1.5B-Instruct"

if not use_mock:
    try:
        response = requests.get(
            f"{VLLM_HOST}/v1/models",
            timeout=5
        )
        response.raise_for_status()

        models = response.json().get("data", [])

        if models:
            model_names = [model["id"] for model in models]
            model_name = st.sidebar.selectbox(
                "Available model",
                model_names
            )
        else:
            st.sidebar.warning("No models found.")

    except requests.RequestException as error:
        st.sidebar.warning(
            f"Could not fetch models. Check vLLM connection. {error}"
        )

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
prompt = st.chat_input("Ask something...")

if prompt:
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            if use_mock:
                answer = (
                    "This is a mock response. Your Streamlit frontend "
                    "is working. Real AI responses will come from "
                    "the vLLM server after deployment."
                )
                st.markdown(answer)

            else:
                payload = {
                    "model": model_name,
                    "messages": st.session_state.messages,
                    "temperature": temperature,
                    "top_p": top_p,
                    "max_tokens": int(max_tokens),
                    "stream": True
                }

                def generate_response():
                    with requests.post(
                        f"{VLLM_HOST}/v1/chat/completions",
                        json=payload,
                        stream=True,
                        timeout=(10, 300)
                    ) as response:

                        if response.status_code != 200:
                            raise requests.HTTPError(
                                f"HTTP {response.status_code}: "
                                f"{response.text}"
                            )

                        for line in response.iter_lines():
                            if not line:
                                continue

                            line = line.decode("utf-8")

                            if not line.startswith("data: "):
                                continue

                            data = line[6:]

                            if data == "[DONE]":
                                break

                            chunk = json.loads(data)
                            content = (
                                chunk.get("choices", [{}])[0]
                                .get("delta", {})
                                .get("content", "")
                            )

                            if content:
                                yield content

                answer = st.write_stream(generate_response())

            st.session_state.messages.append(
                {"role": "assistant", "content": answer}
            )

        except requests.RequestException as error:
            st.error(f"vLLM API error: {error}")

        except (ValueError, KeyError, IndexError) as error:
            st.error(f"Invalid API response: {error}")

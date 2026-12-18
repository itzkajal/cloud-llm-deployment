#!/bin/sh
set -e

echo "Starting Streamlit frontend..."

exec streamlit run app.py \
    --server.address=0.0.0.0 \
    --server.port=8501


#!/bin/bash

echo "=================================="
echo " NVIDIA GPU Detection"
echo "=================================="

# Check NVIDIA utility
if command -v nvidia-smi >/dev/null 2>&1; then

    echo ""
    echo "NVIDIA GPU utility found."

    nvidia-smi

else

    echo ""
    echo "NVIDIA GPU utility not found."
    echo "GPU detection is unavailable on this machine."
fi

# Check Docker GPU runtime
echo ""
echo "Checking Docker GPU runtime..."

if command -v docker >/dev/null 2>&1; then

    RUNTIMES=$(sudo docker info --format '{{json .Runtimes}}' 2>/dev/null)

    echo "Docker runtimes: $RUNTIMES"

    if echo "$RUNTIMES" | grep -q '"nvidia"'; then
        echo "NVIDIA Docker runtime detected."
    else
        echo "NVIDIA Docker runtime not detected."
    fi

else

    echo "Docker is not installed."
fi

echo ""
echo "Note: Current project deployment uses CPU-based inference."
echo "GPU support is a possible future enhancement."

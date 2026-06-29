#!/bin/bash
# Download a comprehensive set of Ollama models including frontier options
# This script downloads models sequentially. Total time: 1-2 hours depending on network.

echo "====== Frontier Ollama Models Download Script ======"
echo "Models will be stored in: $OLLAMA_MODELS"
echo ""

# Fast/Quick models (good for iteration and testing)
echo "[1/7] Downloading Mistral 7B (fastest, ~4 GB)..."
ollama pull mistral:latest

echo ""
echo "[2/7] Downloading Neural Chat 7B (optimized, ~4 GB)..."
ollama pull neural-chat:latest

# Mid-range models (quality + speed balance)
echo ""
echo "[3/7] Downloading Llama 3 8B (solid performer, ~4.7 GB)..."
ollama pull llama3:8b

echo ""
echo "[4/7] Downloading Llama 2 13B (proven quality, ~7.4 GB)..."
ollama pull llama2:13b

# Frontier/Advanced models (cutting edge, slower but more capable)
echo ""
echo "[5/7] Downloading Dolphin Mixtral 8x7B (frontier MoE, ~26 GB - this will take a while)..."
ollama pull dolphin-mixtral:latest

echo ""
echo "[6/7] Downloading Llama 2 70B (frontier large, ~39 GB - very slow, skip if low on space)..."
ollama pull llama2:70b

echo ""
echo "[7/7] Downloading Qwen 72B (frontier alternative, ~43 GB - skip if low on space)..."
ollama pull qwen:72b

echo ""
echo "====== Download Complete ======"
echo "Available models:"
ollama list

echo ""
echo "To use a different model with the evaluation harness:"
echo "  python -m far_sim.evaluate attempts.jsonl --ollama mistral --out eval.json"
echo "  python -m far_sim.evaluate attempts.jsonl --ollama llama3:8b --out eval.json"
echo "  python -m far_sim.evaluate attempts.jsonl --ollama dolphin-mixtral --out eval.json"

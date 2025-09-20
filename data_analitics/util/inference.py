from huggingface_hub import InferenceClient
import os

# --- CLIENTE HUGGINGFACE ---
llm_client = InferenceClient(
    model="mistralai/Mistral-7B-Instruct-v0.3",
    token= os.getenv("HUGGING_FACE_TOKEN"),  # pegue do .env
    timeout=120
)
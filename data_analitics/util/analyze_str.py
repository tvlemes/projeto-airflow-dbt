from huggingface_hub import InferenceClient


def analyze_structure(inference_client: InferenceClient, prompt: str):
    try:
        response = inference_client.chat_completion(messages=[{"role": "user", "content": prompt}])
        return response.choices[0].message["content"].strip()
    
    except Exception as e:
        return f"Erro na análise com IA: {e}"
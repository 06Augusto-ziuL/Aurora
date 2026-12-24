import requests
import json
from core.config import OLLAMA_MODEL, OLLAMA_URL, OLLAMA_TEMPERATURE, OLLAMA_NUM_CTX
from core.prompts import SYSTEM_PROMPT

def perguntar_stream(pergunta: str, historico: list):
    mensagens = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]
    mensagens.extend(normalizar_historico(historico))
    mensagens.append({"role": "user", "content": pergunta})

    payload = {
        "model": OLLAMA_MODEL,
        "messages": mensagens,
        "think": True,
        "options": {
            "temperature": OLLAMA_TEMPERATURE,
            "num_ctx": OLLAMA_NUM_CTX
        },
        "stream": True
    }

    try:
        with requests.post(OLLAMA_URL, json=payload, stream=True, timeout=300) as r:
            r.raise_for_status()
            for linha in r.iter_lines():
                if not linha:
                    continue
                
                pedaco = json.loads(linha).get("message", {}).get("content", "")
                if pedaco:
                    yield pedaco # entrega um pedaço e continua
    except requests.exceptions.RequestException as e:
        yield f"Erro ao falar com o Ollama: {e}"
        
    
def normalizar_historico(historico: list) -> list:
    normalizado = []
    for msg in historico:
        content = msg["content"]
        if isinstance(content, list):
            content = " ".join(
                item["text"] for item in content if item.get("type") == "text"
            )
        normalizado.append({"role": msg["role"], "content": content})
    return normalizado
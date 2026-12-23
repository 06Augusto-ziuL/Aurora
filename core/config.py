from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

OLLAMA_MODEL = "qwen3:4b"
OLLAMA_URL = "http://localhost:11434/api/chat"
OLLAMA_TEMPERATURE = 0.3
OLLAMA_NUM_CTX = 8192

STT_MODEL = "small"

PIPER_MODEL = BASE_DIR / "assets" / "piper_model" / "pt_BR-faber-medium.onnx"
PIPER_CONFIG = BASE_DIR / "assets" / "piper_model" / "pt_BR-faber-medium.onnx.json"
PIPER_LENGTH_SCALE = "1.2"
PIPER_SENTENCE_SILENCE = "0.5"

AUDIO_OUTPUT = BASE_DIR / "assets" / "output.wav"
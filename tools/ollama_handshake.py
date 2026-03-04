import os
import urllib.request
import json

def load_env(filepath='.env'):
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            for line in f:
                if '=' in line and not line.strip().startswith('#'):
                    k, v = line.strip().split('=', 1)
                    os.environ[k] = v

if __name__ == "__main__":
    # Ensure working directory is the project root to find .env
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    load_env(os.path.join(base_dir, '.env'))

    OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "codellama")

    print(f"Testing Ollama connection at {OLLAMA_BASE_URL}...")
    try:
        req = urllib.request.Request(f"{OLLAMA_BASE_URL}/api/tags")
        with urllib.request.urlopen(req) as response:
            if response.status == 200:
                data = json.loads(response.read().decode())
                models = [model['name'] for model in data.get('models', [])]
                print("Ollama is running.")
                print("Available models:")
                for m in models:
                    print(f"  - {m}")
                
                model_found = False
                for m in models:
                    if m.startswith(OLLAMA_MODEL):
                        model_found = True
                        break
                        
                if model_found:
                    print(f"\nSUCCESS: Model '{OLLAMA_MODEL}' found!")
                else:
                    print(f"\nWARNING: Model '{OLLAMA_MODEL}' not found in available models.")
                    print(f"Please install it using: ollama pull {OLLAMA_MODEL}")
            else:
                print(f"ERROR: Received status code {response.status}")
    except Exception as e:
        print(f"ERROR: Could not connect to Ollama. Exception: {e}")
        print("Is Ollama running locally?")

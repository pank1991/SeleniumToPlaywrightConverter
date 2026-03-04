import os
import json
import urllib.request
import urllib.error
import re
import argparse

def load_env(filepath='.env'):
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            for line in f:
                if '=' in line and not line.strip().startswith('#'):
                    k, v = line.strip().split('=', 1)
                    os.environ[k] = v

def process_markdown_codeblock(raw_text: str) -> str:
    """Extract code from markdown block if present."""
    # Match block enclosed in ``` (e.g., ```javascript or ```ts)
    pattern = re.compile(r"```[a-zA-Z]*\n(.*?)```", re.DOTALL)
    match = pattern.search(raw_text)
    if match:
        return match.group(1).strip()
    return raw_text.strip()

def run_conversion(input_payload: dict, output_dir: str) -> dict:
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    load_env(os.path.join(base_dir, '.env'))
    
    ollama_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    model = os.getenv("OLLAMA_MODEL", "codellama")
    
    source_code = input_payload.get("source_code", "")
    language_target = input_payload.get("language_target", "javascript")
    filename = input_payload.get("filename", "converted_test")
    
    if not source_code.strip():
        return {
            "status": "error",
            "error_message": "No source_code provided."
        }
        
    if "." in filename:
        base_filename = filename.rsplit(".", 1)[0]
    else:
        base_filename = filename
        
    ext = ".ts" if language_target.lower() == "typescript" else ".js"
    out_filename = f"{base_filename}{ext}"
    out_file_path = os.path.join(output_dir, out_filename)
        
    system_prompt = f"You are an expert SDET. You convert Selenium TestNG Java test scripts into Playwright scripts in {language_target}. Output only valid executable code, no markdown wrapping unless explicitly requested, no extra explanation."
    user_prompt = f"Convert the following Selenium Java code to Playwright {language_target}:\n\n{source_code}"

    # Prepare Ollama API Payload using Chat endpoint
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        "stream": False,
        "options": {
            "temperature": 0.1
        }
    }
    
    headers = {"Content-Type": "application/json"}
    
    try:
        req = urllib.request.Request(f"{ollama_url}/api/chat", 
                                     data=json.dumps(payload).encode("utf-8"),
                                     headers=headers, 
                                     method="POST")
        # A code conversion might take a moment.
        with urllib.request.urlopen(req, timeout=120) as response:
            if response.status == 200:
                result = json.loads(response.read().decode())
                raw_generated_code = result.get('message', {}).get('content', '')
                
                # Postprocessing
                clean_code = process_markdown_codeblock(raw_generated_code)
                
                os.makedirs(output_dir, exist_ok=True)
                with open(out_file_path, "w", encoding="utf-8") as f:
                    f.write(clean_code)
                    
                return {
                    "converted_code": clean_code,
                    "output_directory": output_dir,
                    "output_file": out_file_path,
                    "status": "success"
                }
            else:
                return {
                    "status": "error",
                    "error_message": f"Ollama HTTP {response.status}"
                }
    except urllib.error.URLError as e:
        return {
            "status": "error",
            "error_message": f"Connection to Ollama failed: {e.reason}"
        }
    except Exception as e:
         return {
            "status": "error",
            "error_message": f"An unexpected error occurred: {str(e)}"
        }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Selenium to Playwright Converter Tool")
    parser.add_argument("--input-json", required=True, help="Path to input payload JSON")
    parser.add_argument("--output-dir", required=True, help="Path to save output code")
    parser.add_argument("--output-json", required=True, help="Path to save output payload JSON")
    
    args = parser.parse_args()
    
    try:
        with open(args.input_json, "r", encoding="utf-8") as f:
            input_data = json.load(f)
            
        result_payload = run_conversion(input_data, args.output_dir)
        
        # ensure output folder for json exists
        os.makedirs(os.path.dirname(args.output_json) or ".", exist_ok=True)
        with open(args.output_json, "w", encoding="utf-8") as f:
            json.dump(result_payload, f, indent=2)
            
        print("Conversion Complete. Status:", result_payload.get("status"))
        if result_payload.get("status") == "error":
            print("Error details:", result_payload.get("error_message"))
        
    except Exception as e:
        print(f"Failed to execute converter: {e}")

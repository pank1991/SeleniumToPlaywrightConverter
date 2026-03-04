from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import subprocess
import json
import os
import uuid

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In pro allow specific origin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ConvertRequest(BaseModel):
    source_code: str
    language_target: str
    filename: str = ""

@app.post("/convert")
def convert_logic(req: ConvertRequest):
    # Setup paths
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    tmp_dir = os.path.join(base_dir, ".tmp")
    os.makedirs(tmp_dir, exist_ok=True)
    
    unique_id = str(uuid.uuid4())[:8]
    input_file = os.path.join(tmp_dir, f"input_{unique_id}.json")
    output_file = os.path.join(tmp_dir, f"output_{unique_id}.json")
    output_dir = os.path.join(tmp_dir, f"code_out_{unique_id}")
    
    # Write input payload
    payload = {
        "source_code": req.source_code,
        "language_target": req.language_target,
        "filename": req.filename or "ConvertedCode"
    }
    
    with open(input_file, "w", encoding="utf-8") as f:
        json.dump(payload, f)
        
    # Execute Tool Layer 
    converter_script = os.path.join(base_dir, "tools", "converter.py")
    
    try:
        process = subprocess.run([
            "python", converter_script,
            "--input-json", input_file,
            "--output-dir", output_dir,
            "--output-json", output_file
        ], capture_output=True, text=True, timeout=120)
        
        if process.returncode != 0:
            raise Exception(f"Tool crashed: {process.stderr}")
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
        
    # Read output payload
    if not os.path.exists(output_file):
        raise HTTPException(status_code=500, detail="Output payload missing from tool execution")
        
    with open(output_file, "r", encoding="utf-8") as f:
        result = json.load(f)
        
    if result.get("status") == "error":
        raise HTTPException(status_code=400, detail=result.get("error_message"))
        
    return result

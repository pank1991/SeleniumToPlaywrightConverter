# 🚀 Selenium to Playwright Converter

A deterministic, locally-hosted tool that converts Selenium Java TestNG tests into modern Playwright JavaScript or TypeScript code. Powered by your local machine using **Ollama** and the **CodeLlama** model, this project is built upon the B.L.A.S.T. (Blueprint, Link, Architect, Stylize, Trigger) protocol and the A.N.T. 3-Layer Architecture.

## 🏗️ Architecture (A.N.T. 3-Layer)

The system ensures reliability by decoupling deterministic business logic from probabilistic AI models:

```mermaid
graph TD;
    subgraph Layer 2: Navigation Layer
    B(FastAPI Backend Server)
    end

    subgraph Layer 3: Tool Layer
    C{converter.py Tool}
    D[Local Ollama: CodeLlama]
    end

    subgraph Layer 4/UI
    A[React Vite Frontend]
    end

    A -- "JSON Payload (Java Code, Target)" --> B
    B -- "Executes script securely" --> C
    C -- "Sends specific engineered prompt" --> D
    D -. "Raw LLM Output" .-> C
    C -- "Parses markdown / clean code" --> B
    B -- "JSON Delivery Pipeline" --> A
```

1. **Architecture (Layer 1):** Detailed markdown SOPs document the core reasoning in the `architecture/` directory.
2. **Navigation (Layer 2):** A lightweight `FastAPI` instance routing API requests, dynamically establishing temporary files, and reading/validating statuses cleanly.
3. **Tools (Layer 3):** Deterministic Python executor (`tools/converter.py`) isolated from HTTP components, solely responsible for interacting with Ollama and formatting the output mathematically securely.

---

## 💻 Prerequisites

Ensure you have the following installed locally:
- **[Ollama](https://ollama.com/)** running locally.
- The `codellama` model fetched via Ollama: `ollama pull codellama`
- **Node.js** (v16+) for the frontend.
- **Python 3.9+** for the backend engine.

---

## 🛠️ Setup & Execution

### 1. Setup the Backend/Engine
In the root directory, install the Python requirements needed for the FastAPI navigation layer:
```bash
pip install fastapi uvicorn
```
*(Make sure your local `.env` validates Ollama connection properties).*

### 2. Setup the Frontend
Navigate into the `frontend` directory and install the Node dependencies:
```bash
cd frontend
npm install
```

### 3. Run the Servers

**Start the Python FastAPI Backend:**
```bash
cd backend
python -m uvicorn main:app --host 0.0.0.0 --port 8000
```

**Start the React Frontend:**  
Open a new terminal session:
```bash
cd frontend
npm run dev
```

### 4. Convert Code!
To access the UI, open your browser to [http://localhost:5173](http://localhost:5173). Paste in your Selenium Java tests (including TestNG annotations like `@Test`), select your target (JavaScript or TypeScript) and hit Convert. 

The converted files will be safely deposited into the local `.tmp/` schema and surfaced cleanly on your UI!

---

## 📜 Principles
- **Self-Annealing/Deterministic Context:** AI only translates logic; deterministic Python handles file storage, I/O boundaries, and parsing.
- **Data-First:** Payload inputs and outputs between Front/Back interfaces strictly align with the `gemini.md` constitution.

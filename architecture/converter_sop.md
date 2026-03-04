# SOP: Selenium to Playwright Core Engine

## North Star Goal
Deterministically convert Selenium Java tests (including TestNG annotations) to their Playwright JS/TS equivalents using local CodeLlama via Ollama.

## Inputs
A JSON Object strictly adhering to the `gemini.md` Input Schema:
```json
{
  "source_code": "...",
  "language_target": "javascript|typescript",
  "filename": "OptionalTest.java"
}
```

## Logic
1. **Validation**: Check that the input directory has Selenium Java content and the prompt logic contains required elements (e.g., proper system prompts). Verify `language_target`.
2. **Preprocessing**: Save the input JSON context safely in memory or `.tmp/input_payload.json` if debugging.
3. **Execution**: Make an HTTP POST request to local Ollama at `http://localhost:11434/api/generate` with the `.env` configured `OLLAMA_MODEL` (e.g., `codellama`).
    - **System Prompt**: "You are an expert SDET. You convert Selenium TestNG Java test scripts into Playwright scripts in {language_target}. Output only valid executable code, no markdown wrapping unless explicitly requested, no extra explanation."
    - **User Prompt**: "Convert the following Selenium Java code to Playwright {language_target}:\n\n{source_code}"
4. **Postprocessing**:
    - Extract code block from markdown (e.g., remove ```javascript and ``` tags if the LLM adds them despite instructions).
    - Save the resulting code to the requested `output_directory` and `output_file` (with appropriate extension `.js` or `.ts`).
    - Generate the final Output Payload JSON.

## Edge Cases
- **No Java code provided**: Halt conversion immediately and return an `error` status.
- **Ollama Timeout/Unreachable**: Implement a timeout on the HTTP request and capture connection errors. Return an `error` status indicating "Local LLM engine unavailable".
- **Compilation/Syntax errors in generated code**: Rely on strict system prompting, but return the string as successfully converted. Code formatters/linters could be added as future Phase 4/5 enhancements.

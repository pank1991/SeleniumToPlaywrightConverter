# SOP: Navigation Layer (Routing)

## Goal
To route data correctly between the UI (or user inputs) and the `converter.py` core tool, acting as the deterministic reasoning layer.

## Logic Flow
1. **Receive Payload**: The Navigation layer (this could be a Node.js backend or a Python Flask/FastAPI server used in the final trigger phase) receives the user input from the front-end.
2. **Format Payload**: It constructs the `{"source_code": "...", "language_target": "...", "filename": "..."}` JSON payload.
3. **Execute Tool**: It executes `python tools/converter.py --input-json <path> --output-dir <path> --output-json <path>`.
4. **Handle Execution State**:
    - Wait for the process to exit (synchronous atomic call).
    - If exit code != 0, return a 500 error to the UI indicating a fatal tool crash.
5. **Parse Results**: Read the resulting `--output-json` file.
    - If `status` == 'success', return the `converted_code` and locations to the UI for display.
    - If `status` == 'error', relay the `error_message` back to the UI.

## Invariants
- The reasoning layer never manipulates the source code directly.
- The reasoning layer relies exclusively on `tools/converter.py` for LLM tasks.

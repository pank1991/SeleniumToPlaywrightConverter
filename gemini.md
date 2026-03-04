# Project Constitution

## Data Schemas
**Input Payload (From UI to Converter Engine)**
```json
{
  "source_code": "string (Selenium Java code including TestNG annotations)",
  "language_target": "string ('javascript' or 'typescript')",
  "filename": "string (optional, name of the test file)"
}
```

**Output Payload (From Converter Engine to UI/FileSystem)**
```json
{
  "converted_code": "string (Playwright JS/TS code)",
  "output_directory": "string (Path to the saved directory)",
  "output_file": "string (Path to the saved file)",
  "status": "string ('success' or 'error')",
  "error_message": "string (present if status is error)"
}
```

## Behavioral Rules
- Prioritize reliability over speed.
- Never guess at business logic.
- Follow B.L.A.S.T. protocol strictly. 
- Operate within A.N.T. 3-layer architecture.
- Self-Annealing repair loop must be followed for errors.

## Architectural Invariants
- Code only begins once Payload shape is confirmed.
- `gemini.md` is law.
- The planning files are memory.
- If logic changes, update the SOP before updating the code.

---
**Maintenance Log**
- Started Initialization (Phase 0).
- Phase 1-3 Completed: `converter.py` atomic script deployed with Ollama connectivity.
- Phase 4-5 Completed: FastAPI Navigation server resolving traffic from React Vite Frontend module. Data shapes in UI properly matched to `converter.py` logic. App execution fully active.


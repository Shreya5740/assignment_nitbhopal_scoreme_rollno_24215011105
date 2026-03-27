# Workflow Decision System

A configurable workflow decision platform that processes requests, evaluates rules,
executes workflow stages, maintains state, records audit logs, and handles failures with retries.

## Features
- Input validation (schema-driven)
- Rule engine with operators (>, <, ==)
- Workflow execution: approve / reject / retry_failed / duplicate
- State management (in-memory, pluggable)
- Audit logs (traceable decisions)
- Idempotency (duplicate request protection)
- External dependency simulation with retry
- Configurable via JSON (no code change for rules)

## Run Instructions
```bash
pip install -r requirements.txt
python -m src.main
```

## Example Output
```json
{
  "status": "approved",
  "request_id": "123",
  "audit": [
    "Request received",
    "Validation passed",
    "Rule min_age: True",
    "Rule max_amount: True",
    "External service success",
    "Workflow completed successfully"
  ]
}
```

## Project Structure
- src/ : core engine
- config/ : workflow + rules config
- tests/ : unit tests
- docs/ : architecture

## Notes
- Replace in-memory DB with persistent DB for production
- Extend with FastAPI for REST endpoints

# Architecture

## Components
- Input Handler
- Rule Engine
- Workflow Engine
- State Store (in-memory)
- Audit Logger

## Flow
Request → Validation → Rule Engine → Workflow → State Update → Audit Log

## Design Decisions
- JSON config for flexibility
- In-memory DB for simplicity
- Retry mechanism for robustness
- Idempotency via request_id tracking

## Trade-offs
- No persistent DB (can be added)
- Simple rule engine (extendable)

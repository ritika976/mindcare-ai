# Architecture Decisions Record (ADR)

## DEC-001: Local Python Environment on Windows
- **Date**: 2026-11-28
- **Context**: On Windows without global python.exe in standard PATH, Python 3.13 is available via WindowsApps (`python -m venv .venv`).
- **Decision**: Create and use a dedicated local virtual environment at `.venv/` using the native Python 3.13 runtime. Run scripts and test runners via `.venv\Scripts\python.exe` and `.venv\Scripts\pytest.exe`.
- **Status**: Accepted.

## DEC-002: Dual-Mode LLM Support (Live API + Deterministic Offline Mock)
- **Date**: 2026-11-28
- **Context**: The system must operate reliably with or without an external LLM API key, and must guarantee safety even when external APIs fail.
- **Decision**: Provide a provider-agnostic LLM interface supporting Gemini API, OpenAI-compatible APIs, and a built-in deterministic Offline Mock LLM for resilient local development, testing, and guaranteed fail-safe execution.
- **Status**: Accepted.

## DEC-003: SQLite for Development with PostgreSQL Support
- **Date**: 2026-11-28
- **Context**: Need lightweight, zero-configuration local development on Windows while ensuring production parity.
- **Decision**: Use SQLAlchemy with SQLite by default (`sqlite:///./mindcare.db`) with Alembic-friendly models easily configurable to PostgreSQL via `DATABASE_URL`.
- **Status**: Accepted.

## DEC-004: Multi-Tiered Safety Screen (Deterministic First)
- **Date**: 2026-11-28
- **Context**: The orchestrator must not be allowed to bypass or soften crisis detection.
- **Decision**: The Safety Screen executes before the orchestrator or any LLM is called. It combines regex-based keyword detection (English, Hindi, Hinglish), local ML risk scoring, and safe static crisis fallbacks.
- **Status**: Accepted.

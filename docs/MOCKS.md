# Mock Components Registry

This document tracks all temporary mocks, stubs, and fallbacks in the MindCare AI codebase.

| Component | File | Status | Description | Production Replacement Requirement |
|---|---|---|---|---|
| Offline Mock LLM | `backend/ai/llm_provider.py` | Active Fallback | Generates deterministic CBT/DBT-inspired compassionate responses when API keys are omitted or external LLM calls fail. | Supply `GEMINI_API_KEY` or `OPENAI_API_KEY` in `.env` and select `gemini` or `openai`. |
| SMS / Notification Gateway | `backend/services/human_support.py` | Stub (`TODO`) | Explicitly returns `dispatched=False, is_simulated_stub=True` and advises calling 112 / 14416 directly instead of falsely claiming alerts were sent. | Twilio or verified Indian SMS gateway integration. |
| Chroma Vector Memory Fallback | `backend/agents/memory_agent.py` | Active + Fallback | Uses persistent `chromadb` vector store alongside SQLite; gracefully falls back to SQLite retrieval if Chroma is unavailable. | Managed vector DB or Chroma server in clustered deployments. |

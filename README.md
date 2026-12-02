# MindCare AI

> **CRITICAL DISCLAIMER**: MindCare AI is an educational and technological **prototype** and **requires thorough clinical, safety, and legal review before any real-world use**. It is **NOT** a medical, psychiatric, or psychological diagnostic or treatment service. If you or someone you know is in crisis in India, please call **Tele-MANAS (`14416` / `1800-891-4416`)** or the **National Emergency Number (`112`)** immediately. Re-verify all crisis helpline numbers in `config/crisis_resources.json` before deployment.

---

## Architecture Overview
- **Deterministic Pre-LLM Safety Screen** (`backend/safety/screen.py`, `backend/safety/rules.py`): Multilingual rules (English, Hindi Devanagari & Romanized, Hinglish) + local ML distress check + optional LLM check. Non-overridable.
- **LangGraph Multi-Agent Orchestrator** (`backend/ai/orchestrator.py`):
  - **Crisis Safety Agent** (`backend/agents/crisis_safety_agent.py`): Immediate de-escalation & fail-safe static Indian helpline delivery.
  - **Emotion Analysis Agent** (`backend/agents/emotion_agent.py`): TF-IDF + Linear SVM classifier trained on Hugging Face `dair-ai/emotion`.
  - **Empathy Agent** (`backend/agents/empathy_agent.py`): Reflective CBT/DBT-inspired dialogue via provider-agnostic LLM (`Gemini`, `OpenAI`, or offline `Mock`).
  - **Wellness Agent** (`backend/agents/wellness_agent.py`): Non-clinical mindfulness & grounding exercises.
  - **Memory Agent** (`backend/agents/memory_agent.py`): Opt-in consensual memory backed by SQLite + ChromaDB vector store.
- **Human Support Service** (`backend/services/human_support.py`): Service layer (not an agent) for anonymized crisis logging and user-managed emergency contacts.
- **Streamlit Frontend (10 Pages)** (`frontend/app.py`): Full Morning Mist light-themed web UI covering all 10 views from `SPEC.md`.

---

## Quickstart (Windows)

### 1. Setup
```powershell
python -m venv .venv
.venv\Scripts\pip.exe install -r requirements.txt
copy .env.example .env
```

### 2. Train / Refresh Emotion ML Model (Optional — pre-trained artifact included)
```powershell
.venv\Scripts\python.exe ml/train.py
```

### 3. Run Backend & Frontend (One Command Each)
In terminal 1 (Backend on `http://127.0.0.1:8000`):
```powershell
.\start_backend.bat
```
In terminal 2 (Frontend on `http://localhost:8501`):
```powershell
.\start_frontend.bat
```

### 4. Run Tests
```powershell
.venv\Scripts\pytest.exe -v tests/
```

---

## Docker Deployment
```powershell
docker compose up --build
```
- Backend API & Swagger Docs: `http://localhost:8000/docs`
- Streamlit Frontend: `http://localhost:8501`

---

## Documentation
- [System Specification](SPEC.md)
- [Architecture Decisions](docs/DECISIONS.md)
- [Dataset License & Details](docs/DATASET.md)
- [ML Model Comparison Report](docs/ML_REPORT.md)
- [Crisis Safety Benchmark Report](docs/SAFETY_REPORT.md)
- [Mocks & Stubs Registry](docs/MOCKS.md)

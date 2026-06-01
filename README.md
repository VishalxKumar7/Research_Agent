# 🤖 AI Research Multi-Agent

A multi-agent AI research pipeline built with **LangGraph**, **FastAPI**, and **PostgreSQL**. Given a topic, the system autonomously searches the web, summarizes findings, and generates a professional research report.

---

## 🏗️ Architecture

The system uses a 3-agent pipeline powered by LangGraph:

```
Search Agent → Summary Agent → Reviewer Agent
```

- **Search Agent** — Queries the web using Tavily API
- **Summary Agent** — Extracts key points and summarizes results using GPT-4o-mini
- **Reviewer Agent** — Writes a professional research report

---

## 📁 Project Structure

```
AI_Research_Multi_Agent/
├── main.py               # FastAPI app & endpoints
├── frontend.py           # Streamlit UI
├── pyproject.toml        # Dependencies
├── requirements.txt      
├── .env                  # Environment variables (not pushed)
│
├── graphs/
│   ├── agent.py          # Search, Summary, Reviewer agents
│   ├── state.py          # LangGraph state definition
│
├── workflow/
│   └── workflow.py       # LangGraph graph definition
│
├── database/
│   ├── connection.py     # SQLAlchemy engine & session
│   ├── crud.py           # Database operations
│   └── model.py          # ORM models
│
└── schema/
    └── model.py          # Pydantic request/response schemas
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.12+
- PostgreSQL
- [uv](https://docs.astral.sh/uv/) package manager
- OpenAI API key
- Tavily API key

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/AI_Research_Multi_Agent.git
cd AI_Research_Multi_Agent
```

2. **Install dependencies**
```bash
uv sync
```

3. **Set up environment variables**

Create a `.env` file in the root directory:
```env
DATABASE_URL=postgresql://your_user:your_password@localhost:5432/your_db
OPENAI_API_KEY=your_openai_api_key
TAVILY_API_KEY=your_tavily_api_key
```

4. **Run the FastAPI server**
```bash
uvicorn main:app --reload
```

5. **Run the Streamlit UI** (in a separate terminal)
```bash
streamlit run frontend.py
```

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| POST | `/research` | Generate a new research report |
| GET | `/reports` | Fetch all past reports |

### Example Request

```bash
curl -X POST "http://127.0.0.1:8000/research" \
  -H "Content-Type: application/json" \
  -d '{"topic": "GPT-5 release"}'
```

### Example Response

```json
{
  "session_id": "uuid-here",
  "topic": "GPT-5 release",
  "key_points": ["point 1", "point 2"],
  "final_report": "## Executive Summary...",
  "sources": ["https://..."]
}
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Agents | LangGraph, LangChain |
| LLM | OpenAI GPT-4o-mini |
| Search | Tavily API |
| Backend | FastAPI |
| Database | PostgreSQL + SQLAlchemy |
| Checkpointing | LangGraph PostgresSaver |
| Frontend | Streamlit |

---

## 📄 License

MIT License

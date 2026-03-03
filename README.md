# AI Code Analyzer

An end-to-end **AI-powered code review and repository analysis** tool built with:

- **Backend:** FastAPI, Python, asynchronous agents, subprocess-based LLM tools  
- **Frontend:** React / TypeScript (single-page app)  
- **LLM:** Adesso AI Hub (company LLM proxy)  
- **Features:**
  - AI code review (security, performance, code quality)
  - Repository structure & language detection
  - Static security scan (secrets)
  - Multi-step workflow with progress and detailed UI

---

## ✨ Features

- **Repository analysis workflow**
  - Detects languages and file types
  - Collects repository structure and entry points
  - Computes language-specific metrics (e.g. Dart LOC)
  - Runs static security scan for secrets
  - Calls an AI model to perform a deep code review
  - Generates a high-level textual summary + numeric scores

- **AI Code Review**
  - Uses a structured JSON schema:
    - High-level overview
    - Architecture description (layers, components, patterns, concerns)
    - Issues by category:
      - Code quality
      - Performance
      - Security
    - Best practices: observations & recommendations
    - Overall recommendation
  - Each issue includes:
    - `severity` (`low | medium | high | critical`)
    - `file`
    - `line_range`
    - `summary`
    - `details`
    - `suggested_fix`

- **Frontend UX**
  - Clear progress indicator and workflow stepper
  - Repository overview + score cards
  - AI review section with:
    - Overview & architecture chips
    - Issues grouped by category
    - Per-file expandable issue lists
  - Repository structure (top directories, entry points)
  - Languages / file types
  - Static security scan summary
  - “Download full report as JSON”

---

## 🧱 Architecture

```text
.
├─ backend/
│  ├─ app/
│  │  ├─ main.py              # FastAPI entrypoint
│  │  ├─ agents/
│  │  │  ├─ orchestrator.py   # Orchestrates multi-step analysis
│  │  │  ├─ base_agent.py
│  │  │  └─ language_agent.py
│  │  ├─ plugins/
│  │  │  ├─ ai_code_review_subproc_tool.py  # Tool wrapper (subprocess)
│  │  │  ├─ ai_code_review_tool.py          # Subprocess script calling LLM
│  │  │  ├─ ai_summary_tool.py              # Summarization tool
│  │  │  └─ other tools (detect_languages, basic_security_scan, etc.)
│  │  ├─ jobs/
│  │  │  └─ analysis_job.py   # Orchestrator entry for a job
│  │  ├─ config.py            # Settings (AI keys, base URL, model)
│  │  └─ registry.py          # Tool registration
│  ├─ venv/                   # Python virtualenv (ignored by git)
│  └─ ...
└─ frontend/
   ├─ src/
   │  ├─ components/
   │  │  └─ CodeAnalyzer.tsx  # Main UI for analysis workflow & report
   │  └─ ...
   ├─ package.json
   └─ ...

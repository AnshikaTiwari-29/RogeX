<div align="center">
  <img src="assets/logo.png" alt="RogeX Logo" width="88" />
  <h1>RogeX — Student Learning &amp; Intelligent PDF Assistant</h1>
  <p><strong>Your Learning. Your Intelligence.</strong></p>
  <p>
    <img src="https://img.shields.io/badge/Python-3.10%2B-101B2D?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
    <img src="https://img.shields.io/badge/Streamlit-1.38%2B-1D8F78?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit" />
    <img src="https://img.shields.io/badge/Architecture-MVC-21A58B?style=for-the-badge" alt="MVC Architecture" />
    <img src="https://img.shields.io/badge/Phase-Frontend%20Prototype-F4F1E8?style=for-the-badge&labelColor=101B2D" alt="Frontend Prototype" />
  </p>
</div>

---

## Overview

**RogeX** is a modern, academic SaaS frontend workspace built exclusively with **Python**, **Streamlit**, and **Custom CSS**. It helps university students organize study PDFs, explore conversational Q&A, manage smart notes, take interactive practice quizzes, revise with flashcards, run PDF utility workflows, and compare documents side by side.

> **Frontend-Only Prototype Notice:** This phase is **100% frontend** using Streamlit `st.session_state` and clearly labelled sample responses. No live AI model, external API key, database, or authentication backend is connected yet.

---

## Key Features

| Workspace Page | Purpose & Interactive Capabilities |
| :--- | :--- |
| **Home** | Welcome hub with 4 clickable quick-action feature cards, Getting Started CTA, and live sample workspace metrics. |
| **AI Chat** | Conversational study workspace with sidebar chat history, `+ New Chat`, active PDF context selector, 5 suggested prompt chips, timestamps, copyable responses, and bottom-anchored composer. |
| **My Documents** | Multi-PDF drag-and-drop `st.file_uploader`, search filter, structured document table with metadata, inline preview, remove action, and empty-state restore. |
| **Smart Notes** | Create, search, filter by subject, edit Markdown study notes inline, delete notes, and export notes as `.md` files. |
| **Quiz Generator** | Configure document, subject, question count, difficulty (`Easy`, `Medium`, `Hard`), and type (`MCQ`, `Short Answer`, `Mixed`) with instant answer feedback and score summary. |
| **Flashcards** | Subject-filtered active recall decks featuring front/back card flipping, deck shuffling, reviewed tracking, and progress bar. |
| **PDF Tools** | Four dedicated frontend utility panels (**Merge PDF**, **Split PDF**, **Extract Text**, **Download PDF**) with file selection and downloadable sample output previews. |
| **Document Comparison** | Side-by-side comparison of two selected documents highlighting Common Topics, Different Topics, Important Observations, and `.txt` export. |

---

## Design System & Visual Theme

Crafted for high readability and calm academic focus, RogeX pairs a **Midnight Navy** navigation rail with a warm **Ivory** workspace and **Teal Green** interactive accents:

| Role | Color | Hex |
| :--- | :--- | :--- |
| **Sidebar Surface** | Midnight Navy | `#101B2D` |
| **Primary Action & Accent** | Teal Green | `#1D8F78` (hover `#167360`) |
| **Success & Status Badges** | Emerald Teal | `#21A58B` |
| **Workspace Canvas** | Warm Ivory | `#F7F6F1` |
| **Elevated Ivory Tint** | Soft Cream Ivory | `#FBF9F3` |
| **Card & Input Surfaces** | Pure White | `#FFFFFF` |
| **Primary Text** | Deep Slate Ink | `#172033` |
| **Secondary Text** | Muted Slate | `#718096` |

- **Typography:** `Inter` (`400`–`800`) with system sans-serif fallbacks.
- **Responsive Layout:** Desktop ~`270px` fixed sidebar with automatic collapsible drawer and stacked columns on tablet and mobile viewports.

---

## MVC Architecture

RogeX is structured around a clean **Model–View–Controller (MVC)** pattern adapted for Streamlit's reactive execution model, keeping state/data cleanly separated from presentation components and routing/action control:

```mermaid
flowchart LR
    User["Student / Browser UI"] -->|Clicks & Inputs| C

    subgraph C["Controller Layer"]
        Router["app.py (main & page_routes)"]
        Actions["Event Handlers & Callbacks\n(create_new_chat, _append_exchange,\n_build_demo_quiz, _switch_deck)"]
    end

    subgraph M["Model Layer"]
        State["components/state.py\n(init_session_state & Domain Data)"]
        Session["st.session_state\n(documents, chats, notes,\nquiz_questions, flashcards)"]
    end

    subgraph V["View Layer"]
        Sidebar["components/sidebar.py"]
        Shared["components/cards.py & chat_ui.py"]
        Pages["views/*.py (8 Workspace Pages)"]
        Theme["styles/style.css & assets/logo.png"]
    end

    C -->|Mutates / Queries| M
    M -->|Provides State| V
    C -->|Dispatches Active Route| V
    V -->|Renders HTML/Streamlit UI| User
```

### Layer Breakdown

1. **Model (`components/state.py` + `st.session_state`)**
   - Defines all domain entities and initial sample datasets (`SAMPLE_DOCUMENTS`, `SAMPLE_CHATS`, `SAMPLE_NOTES`, `SAMPLE_FLASHCARD_DECKS`, `SAMPLE_QUIZ_BANK`).
   - Initializes and normalizes state via `init_session_state()` and provides state mutation helpers (`create_new_chat()`, `navigate_to()`, `format_file_size()`).
   - Acts as the single source of truth across page switches within a user session.

2. **View (`views/` + `components/sidebar.py`, `components/cards.py`, `components/chat_ui.py` + `styles/style.css`)**
   - **Page Views (`views/*.py`):** Pure UI rendering functions (`render_home()`, `render_chat()`, `render_documents()`, `render_notes()`, `render_quiz()`, `render_flashcards()`, `render_pdf_tools()`, `render_compare()`) built from native Streamlit widgets and semantic HTML/CSS wrappers.
   - **Reusable UI Components (`components/`):** Encapsulate shared layouts—`render_sidebar()`, `render_topbar()`, `render_feature_card()`, `render_stat_card()`, `render_empty_state()`, and `render_chat_message()`.
   - **Presentation Styling (`styles/style.css`, `.streamlit/config.toml`, `assets/logo.png`):** Enforces consistent spacing, responsive breakpoints, and the Midnight Navy / Teal / Ivory palette.

3. **Controller (`app.py` + interactive event handlers)**
   - `app.py` configures the page (`st.set_page_config`), injects the CSS design system (`load_css()`), ensures the Model is initialized (`init_session_state()`), renders navigation (`render_sidebar()`), and routes `st.session_state["current_page"]` through `page_routes` to the target View.
   - Action handlers inside views and components (e.g., `+ New Chat`, suggested prompt chips, PDF uploads/removals, note CRUD, quiz answer submission, flashcard flipping/shuffling, tool switching, document comparison) validate inputs, mutate the Model, and trigger `st.rerun()` so the View reflects the updated state immediately.

---

## Project Structure

```text
RogeX/
├── .streamlit/
│   └── config.toml            # Streamlit theme colors & minimal client config
├── assets/
│   └── logo.png               # RogeX RX monogram brand emblem (512x512 RGBA)
├── components/
│   ├── __init__.py
│   ├── state.py               # [Model] Session state initialization & sample datasets
│   ├── sidebar.py             # [View] Persistent Midnight Navy navigation rail
│   ├── cards.py               # [View] Top bar, feature cards, metrics & empty states
│   └── chat_ui.py             # [View/Helper] Message cards, copy box & demo replies
├── styles/
│   └── style.css              # [View] Custom CSS design system & responsive rules
├── views/
│   ├── __init__.py
│   ├── home.py                # [View] Welcome screen & quick-start cards
│   ├── chat.py                # [View] Conversational study workspace
│   ├── documents.py           # [View] PDF upload, search, preview & removal
│   ├── notes.py               # [View] Smart Notes editor, filtering & Markdown export
│   ├── quiz.py                # [View] Interactive MCQ / Short Answer quiz runner
│   ├── flashcards.py          # [View] Flip & shuffle active-recall decks
│   ├── pdf_tools.py           # [View] Merge, Split, Extract Text & Download utilities
│   └── compare.py             # [View] Side-by-side document comparison workspace
├── app.py                     # [Controller] Application entry point & page router
├── requirements.txt           # Python dependencies
├── .env.example               # Environment template (none required in Phase 1)
├── .gitignore                 # Excludes .venv, __pycache__, .env & secrets
└── README.md                  # Project documentation
```

---

## Quick Start (Run Locally)

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd "RogeX AI"
```

### 2. Create a Virtual Environment & Install Dependencies
```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS / Linux:
# source .venv/bin/activate

pip install -r requirements.txt
```

### 3. Run the Application
```bash
streamlit run app.py
```

Open the local URL printed by Streamlit (typically `http://localhost:8501`).

---

## Deploying to Streamlit Community Cloud

Because this phase is **frontend-only**, no API keys or environment variables are needed:

1. Push the repository to GitHub (`.gitignore` already excludes `.venv/`, `__pycache__/`, `.env`, and `.streamlit/secrets.toml`).
2. In **Streamlit Community Cloud**, select your repository and branch, and set **Main file path** to `app.py`.
3. Leave **App Settings → Secrets** empty and click **Deploy**.

---

## Future Roadmap (Phase 2 — Backend Integration)

Thanks to the MVC separation, backend services can be plugged into `components/state.py` and dedicated service modules without rewriting the UI views:
- Connect an LLM provider (e.g., Gemini API or OpenAI API) via `st.secrets` for live RAG Q&A and summarization.
- Integrate `pypdf` / `pymupdf` for real PDF text extraction, splitting, and merging.
- Add persistent user storage (PostgreSQL / Supabase / SQLite) for documents, notes, and quiz history.

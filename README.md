# RogeX — Student Learning & Intelligent PDF Assistant (Frontend Prototype)

RogeX is an academic SaaS frontend prototype built with **Python**, **Streamlit**, and **Custom CSS**. It provides a multi-page study workspace where students can explore document-based chat, PDF management, smart notes, quizzes, flashcards, PDF utilities, and document comparison.

> **Frontend Only Notice:** This repository is a frontend UI/UX prototype using Streamlit session state and clearly labelled sample responses. No live AI models, external APIs, databases, or authentication backends are connected.

## Project Structure

```text
RogeX/
├── .streamlit/
│   └── config.toml        # Streamlit theme & minimal client config
├── app.py                 # Main Streamlit application & router
├── requirements.txt       # Python dependencies
├── assets/
│   └── logo.png           # RogeX geometric brand logo
├── styles/
│   └── style.css          # Custom academic SaaS design system & responsive rules
├── components/
│   ├── __init__.py
│   ├── state.py           # Session state initialization & sample demo data
│   ├── sidebar.py         # Persistent Midnight Navy left sidebar
│   ├── cards.py           # Reusable top bar, feature cards, stats, empty states
│   └── chat_ui.py         # Chat message cards, copy helper & sample responses
└── views/
    ├── __init__.py
    ├── home.py            # Welcome page, 4 feature cards & demo metrics
    ├── chat.py            # AI Chat workspace with prompt chips & composer
    ├── documents.py       # My Documents PDF upload, preview & removal
    ├── notes.py           # Smart Notes creator, editor, filter & download
    ├── quiz.py            # Quiz Generator with MCQ/Short Answer & score summary
    ├── flashcards.py      # Interactive flip/shuffle flashcard decks
    ├── pdf_tools.py       # Merge, Split, Extract Text, Download PDF demo tools
    └── compare.py         # Document Comparison side-by-side workspace
```

## Run Locally

1. Install dependencies (if Streamlit is not already installed):
   ```bash
   pip install -r requirements.txt
   ```
2. Launch the Streamlit application:
   ```bash
   streamlit run app.py
   ```

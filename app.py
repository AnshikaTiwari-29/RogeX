from __future__ import annotations

from pathlib import Path
import streamlit as st

from components.sidebar import render_sidebar
from components.state import init_session_state
from views.chat import render_chat
from views.compare import render_compare
from views.documents import render_documents
from views.flashcards import render_flashcards
from views.home import render_home
from views.notes import render_notes
from views.pdf_tools import render_pdf_tools
from views.quiz import render_quiz


def load_css() -> None:
    """Load custom SaaS CSS stylesheet from styles/style.css."""
    css_path = Path(__file__).resolve().parent / "styles" / "style.css"
    if css_path.exists():
        st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)


def main() -> None:
    """Entry point for the RogeX Streamlit frontend application."""
    logo_path = Path(__file__).resolve().parent / "assets" / "logo.png"
    st.set_page_config(
        page_title="RogeX — Student Learning & PDF Assistant",
        page_icon=str(logo_path) if logo_path.exists() else None,
        layout="wide",
        initial_sidebar_state="expanded",
    )

    load_css()
    init_session_state()
    render_sidebar()

    page_routes = {
        "Home": render_home,
        "AI Chat": render_chat,
        "My Documents": render_documents,
        "Smart Notes": render_notes,
        "Quiz Generator": render_quiz,
        "Flashcards": render_flashcards,
        "PDF Tools": render_pdf_tools,
        "Document Comparison": render_compare,
    }

    active_page = st.session_state.get("current_page", "Home")
    renderer = page_routes.get(active_page, render_home)
    renderer()


if __name__ == "__main__":
    main()

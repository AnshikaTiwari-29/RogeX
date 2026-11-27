from __future__ import annotations

import streamlit as st

from components.cards import render_feature_card, render_stat_card, render_topbar
from components.state import navigate_to


def render_home() -> None:
    """Render the RogeX Home welcome workspace."""
    render_topbar(
        title="Home",
        description="Academic workspace overview and quick study actions",
        action_label="Upload PDF",
        action_page="My Documents",
        action_key="home_top_upload",
    )

    # Hero Welcome Section
    st.markdown(
        """
        <div class="rx-hero">
            <span class="rx-hero-badge">Student Learning Workspace • Frontend Prototype</span>
            <h1 class="rx-hero-title">Welcome to <span style="font-weight:800; color:#101B2D;">Roge<span style="color:#1D8F78;">X</span></span></h1>
            <p class="rx-hero-sub">
                Your personal academic intelligence assistant. Learn smarter, understand faster and make every document count.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Four Feature Cards in a clean 2-column layout
    col1, col2 = st.columns(2, gap="medium")
    with col1:
        render_feature_card(
            title="Summarize My PDF",
            description="Transform lengthy academic documents into concise, easy-to-understand summaries.",
            icon_glyph="&#9776;",
            button_label="Try Summarize Prompt",
            key="home_card_summarize",
            target_page="AI Chat",
            preset_prompt="Summarize my uploaded PDF.",
        )
    with col2:
        render_feature_card(
            title="Ask Your Documents",
            description="Ask questions and find accurate information from your uploaded study materials.",
            icon_glyph="?",
            button_label="Open AI Chat",
            key="home_card_ask",
            target_page="AI Chat",
        )

    st.markdown('<div style="height: 0.65rem;"></div>', unsafe_allow_html=True)

    col3, col4 = st.columns(2, gap="medium")
    with col3:
        render_feature_card(
            title="Explain Difficult Concepts",
            description="Understand complex academic topics through simple explanations and examples.",
            icon_glyph="&#9670;",
            button_label="Explain a Concept",
            key="home_card_explain",
            target_page="AI Chat",
            preset_prompt="Explain this topic in simple language.",
        )
    with col4:
        render_feature_card(
            title="Generate Study Questions",
            description="Create MCQs, practice questions and revision material from your documents.",
            icon_glyph="&#10003;",
            button_label="Open Quiz Generator",
            key="home_card_quiz",
            target_page="Quiz Generator",
        )

    # Getting Started Section
    st.markdown(
        """
        <div class="rx-cta-box">
            <div class="rx-cta-title">Getting Started</div>
            <p class="rx-cta-text">
                Start by uploading your study material and let RogeX help you learn.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    cta_col1, cta_col2, _ = st.columns([1.3, 1.3, 3.0])
    with cta_col1:
        if st.button("Upload PDF", icon=":material/upload_file:", type="primary", key="home_cta_upload", use_container_width=True):
            navigate_to("My Documents")
            st.rerun()
    with cta_col2:
        if st.button("Explore Smart Notes", icon=":material/edit_note:", key="home_cta_notes", use_container_width=True):
            navigate_to("Smart Notes")
            st.rerun()

    st.markdown(
        '<div style="margin: 1.4rem 0 0.65rem 0; font-size:0.9rem; font-weight:600; color:#172033;">'
        'Workspace Overview <span style="font-weight:400; color:#718096; font-size:0.8rem;">(Sample Demo Statistics)</span>'
        "</div>",
        unsafe_allow_html=True,
    )

    s1, s2, s3, s4 = st.columns(4, gap="medium")
    with s1:
        render_stat_card("Documents Uploaded", str(len(st.session_state.documents)), "Sample Demo")
    with s2:
        render_stat_card("Study Notes Created", str(len(st.session_state.notes)), "Sample Demo")
    with s3:
        render_stat_card("Questions Generated", "24", "Sample Demo")
    with s4:
        render_stat_card("Learning Sessions", str(len(st.session_state.chats)), "Sample Demo")

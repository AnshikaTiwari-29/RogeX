from __future__ import annotations

import base64
import html
from pathlib import Path
import streamlit as st

from components.state import NAV_ITEMS, create_new_chat, navigate_to


def _get_logo_base64() -> str:
    """Load assets/logo.png as base64 for crisp inline sidebar branding."""
    logo_path = Path(__file__).resolve().parent.parent / "assets" / "logo.png"
    if not logo_path.exists():
        return ""
    return base64.b64encode(logo_path.read_bytes()).decode("ascii")


def render_sidebar() -> None:
    """Render the persistent Midnight Navy left sidebar (~270px)."""
    with st.sidebar:
        logo_b64 = _get_logo_base64()
        logo_tag = (
            f'<img src="data:image/png;base64,{logo_b64}" class="rx-brand-logo" alt="RogeX Logo" />'
            if logo_b64
            else '<div class="rx-avatar-circle">R</div>'
        )
        st.markdown(
            f"""
            <div class="rx-brand">
                {logo_tag}
                <div class="rx-brand-text">
                    <span class="rx-brand-name">RogeX</span>
                    <span class="rx-brand-tag">Your Learning. Your Intelligence.</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown('<div class="rx-new-chat-wrap">', unsafe_allow_html=True)
        if st.button("+ New Chat", key="sidebar_new_chat", use_container_width=True):
            create_new_chat()
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="rx-sidebar-label">Workspace</div>', unsafe_allow_html=True)
        current_page = st.session_state.current_page
        for label, icon_name in NAV_ITEMS:
            wrap_class = "rx-nav-item-active" if current_page == label else "rx-nav-item"
            st.markdown(f'<div class="{wrap_class}">', unsafe_allow_html=True)
            if st.button(label, icon=icon_name, key=f"nav_{label}", use_container_width=True):
                navigate_to(label)
                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<hr />", unsafe_allow_html=True)

        # Recent Chats section
        st.markdown('<div class="rx-sidebar-label">Recent Chats</div>', unsafe_allow_html=True)
        chat_items = list(reversed(list(st.session_state.chats.values())))[:4]
        for chat in chat_items:
            is_active = (
                st.session_state.current_page == "AI Chat"
                and st.session_state.active_chat_id == chat["id"]
            )
            c_class = "rx-chat-link-active" if is_active else "rx-chat-link"
            short_title = chat["title"][:24] + ("..." if len(chat["title"]) > 24 else "")
            st.markdown(f'<div class="{c_class}">', unsafe_allow_html=True)
            if st.button(
                short_title,
                icon=":material/chat:",
                key=f"recent_{chat['id']}",
                use_container_width=True,
            ):
                st.session_state.active_chat_id = chat["id"]
                navigate_to("AI Chat")
                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<hr />", unsafe_allow_html=True)

        # Uploaded Documents section
        doc_count = len(st.session_state.documents)
        st.markdown(
            f'<div class="rx-sidebar-label">Uploaded Documents ({doc_count})</div>',
            unsafe_allow_html=True,
        )
        if doc_count == 0:
            st.markdown(
                '<div style="font-size:0.76rem; color:#64748B; padding:0.2rem 0.45rem;">'
                "No PDFs uploaded yet.</div>",
                unsafe_allow_html=True,
            )
        else:
            items_html = ['<div class="rx-sidebar-doc-list">']
            for doc in st.session_state.documents[:4]:
                safe_name = html.escape(doc["name"])
                items_html.append(
                    f'<div class="rx-sidebar-doc-item" title="{safe_name}">'
                    f'<span class="rx-sidebar-doc-name">{safe_name}</span>'
                    '<span class="rx-sidebar-doc-dot" title="Ready (Demo)"></span>'
                    "</div>"
                )
            if doc_count > 4:
                items_html.append(
                    f'<div style="font-size:0.72rem; color:#94A3B8; padding:0.15rem 0.35rem;">'
                    f"+ {doc_count - 4} more document(s)</div>"
                )
            items_html.append("</div>")
            st.markdown("".join(items_html), unsafe_allow_html=True)

        # User Profile section at the bottom
        st.markdown(
            """
            <div class="rx-sidebar-profile">
                <div class="rx-avatar-circle">AR</div>
                <div class="rx-profile-info">
                    <span class="rx-profile-name">Aarav Rao</span>
                    <span class="rx-profile-meta">B.Sc. Computer Science • Demo</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

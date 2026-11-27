from __future__ import annotations

from datetime import datetime
import html
import streamlit as st

from components.cards import render_topbar
from components.chat_ui import SUGGESTED_PROMPTS, get_demo_response, render_chat_message
from components.state import create_new_chat


def _append_exchange(chat: dict, user_prompt: str) -> None:
    """Append a user message and a sample frontend AI response to the active chat."""
    now_str = datetime.now().strftime("%I:%M %p").lstrip("0")
    if not chat["messages"]:
        chat["title"] = user_prompt[:28] + ("..." if len(user_prompt) > 28 else "")
    chat["messages"].append({"role": "user", "content": user_prompt, "timestamp": now_str})
    chat["messages"].append(
        {
            "role": "assistant",
            "content": get_demo_response(user_prompt, chat.get("doc_name", "")),
            "timestamp": now_str,
        }
    )
    chat["updated"] = "Just now"


def render_chat() -> None:
    """Render the AI Chat workspace with history, chips, and bottom message composer."""
    render_topbar(
        title="AI Chat",
        description="Conversational study workspace with sample frontend responses",
        action_label="+ New Chat",
        action_page="__NEW_CHAT__",
        action_key="chat_top_new_chat",
    )

    chat_id = st.session_state.active_chat_id
    if chat_id not in st.session_state.chats:
        chat_id = next(iter(st.session_state.chats.keys()))
        st.session_state.active_chat_id = chat_id
    chat = st.session_state.chats[chat_id]

    # Conversation heading & active PDF selector
    doc_names = [d["name"] for d in st.session_state.documents] or ["No PDF uploaded (Demo)"]
    current_doc = chat.get("doc_name", doc_names[0])
    if current_doc not in doc_names:
        doc_names = [current_doc] + doc_names

    with st.container(border=True):
        h1, h2, h3 = st.columns([2.4, 2.0, 1.0], vertical_alignment="center")
        with h1:
            st.markdown(
                f"""
                <div>
                    <div style="font-size:1.02rem; font-weight:700; color:#172033;">
                        {html.escape(chat["title"])}
                    </div>
                    <div style="font-size:0.78rem; color:#718096; margin-top:2px;">
                        Conversation ID: {html.escape(chat_id)} &bull; Updated {html.escape(chat["updated"])}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with h2:
            selected_doc = st.selectbox(
                "Active Study PDF",
                options=doc_names,
                index=doc_names.index(current_doc),
                key=f"chat_doc_select_{chat_id}",
                label_visibility="collapsed",
            )
            chat["doc_name"] = selected_doc
        with h3:
            if st.button("New Chat", icon=":material/add:", key="chat_inline_new", use_container_width=True):
                create_new_chat(doc_name=selected_doc)
                st.rerun()

    # Chat message history
    if not chat["messages"]:
        st.markdown(
            """
            <div class="rx-empty-state" style="margin-top:0.5rem;">
                <div class="rx-empty-title">Start a new study conversation</div>
                <div class="rx-empty-desc">
                    Choose a suggested prompt below or type a question about your PDF in the composer at the bottom.
                    Responses shown in this prototype are clearly labelled frontend demo samples.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        for idx, msg in enumerate(chat["messages"]):
            render_chat_message(msg, idx, chat_id)

    # Suggested prompt chips
    st.markdown(
        '<div style="font-size:0.78rem; font-weight:600; color:#718096; margin: 0.75rem 0 0.4rem 0;">'
        "Suggested Prompts</div>",
        unsafe_allow_html=True,
    )
    row1 = st.columns(3, gap="small")
    for idx, prompt_text in enumerate(SUGGESTED_PROMPTS[:3]):
        with row1[idx]:
            st.markdown('<div class="rx-chip-wrap">', unsafe_allow_html=True)
            if st.button(prompt_text, key=f"chip_{chat_id}_{idx}", use_container_width=True):
                _append_exchange(chat, prompt_text)
                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)

    row2 = st.columns([1.5, 1.5, 1.5])
    for idx, prompt_text in enumerate(SUGGESTED_PROMPTS[3:]):
        with row2[idx]:
            st.markdown('<div class="rx-chip-wrap">', unsafe_allow_html=True)
            if st.button(prompt_text, key=f"chip_{chat_id}_{idx + 3}", use_container_width=True):
                _append_exchange(chat, prompt_text)
                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)

    # Visually fixed bottom chat input
    user_input = st.chat_input(
        f"Ask RogeX about {chat['doc_name']} (Frontend Demo)...",
        key=f"chat_composer_{chat_id}",
    )
    if user_input and user_input.strip():
        _append_exchange(chat, user_input.strip())
        st.rerun()

from __future__ import annotations

import copy
from datetime import datetime
import html
import streamlit as st

from components.cards import render_empty_state, render_topbar
from components.state import SAMPLE_DOCUMENTS, format_file_size, navigate_to


def render_documents() -> None:
    """Render the My Documents PDF management workspace."""
    render_topbar(
        title="My Documents",
        description="Upload, preview, and organize your academic PDF files (frontend demo)",
        action_label="Ask AI Chat",
        action_page="AI Chat",
        action_key="docs_top_chat",
    )

    # Upload area
    with st.container(border=True):
        st.markdown(
            """
            <div style="margin-bottom:0.5rem;">
                <div style="font-size:0.98rem; font-weight:600; color:#172033;">Upload Study PDFs</div>
                <div style="font-size:0.82rem; color:#718096;">
                    Drag and drop one or more PDF files or click Browse Files. File metadata is stored in session state for frontend preview only.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        uploaded_files = st.file_uploader(
            "Select PDF files",
            type=["pdf"],
            accept_multiple_files=True,
            label_visibility="collapsed",
            key="doc_uploader",
        )
        if uploaded_files:
            existing_keys = {(d["name"], d["size"]) for d in st.session_state.documents}
            added_count = 0
            today_str = datetime.now().strftime("%b %d, %Y")
            for uf in uploaded_files:
                size_str = format_file_size(uf.size)
                if (uf.name, size_str) not in existing_keys:
                    new_id = f"doc_{len(st.session_state.documents) + 1}_{abs(hash(uf.name)) % 10000}"
                    st.session_state.documents.insert(
                        0,
                        {
                            "id": new_id,
                            "name": uf.name,
                            "size": size_str,
                            "upload_date": today_str,
                            "status": "Ready (Demo)",
                            "pages": max(1, round(uf.size / 65000)),
                            "subject": "Uploaded PDF",
                            "excerpt": (
                                f"Frontend file selection confirmed for '{uf.name}' ({size_str}). "
                                "Actual PDF parsing and vector indexing will connect in the backend phase."
                            ),
                        },
                    )
                    existing_keys.add((uf.name, size_str))
                    added_count += 1
            if added_count:
                st.success(f"Added {added_count} PDF document(s) to your session workspace.")

    # Search and toolbar controls
    c1, c2, c3 = st.columns([2.8, 1.1, 1.1], vertical_alignment="center")
    with c1:
        search_q = st.text_input(
            "Search documents",
            placeholder="Filter documents by file name or subject...",
            label_visibility="collapsed",
            key="doc_search_input",
        )
    with c2:
        if st.button("Restore Demo PDFs", icon=":material/refresh:", key="docs_restore", use_container_width=True):
            st.session_state.documents = copy.deepcopy(SAMPLE_DOCUMENTS)
            st.session_state.preview_doc_id = None
            st.rerun()
    with c3:
        if st.button("Clear All", icon=":material/delete_sweep:", key="docs_clear_all", use_container_width=True):
            st.session_state.documents = []
            st.session_state.preview_doc_id = None
            st.rerun()

    docs = st.session_state.documents
    if search_q.strip():
        q = search_q.strip().lower()
        docs = [d for d in docs if q in d["name"].lower() or q in d.get("subject", "").lower()]

    if not st.session_state.documents:
        render_empty_state(
            "No PDF documents uploaded yet",
            "Use the Browse Files area above to select PDF study materials, or click 'Restore Demo PDFs' to load sample files.",
        )
        return

    if not docs:
        render_empty_state(
            "No matching documents found",
            "Try clearing your search filter to view all documents in your workspace.",
        )
        return

    # Table Header
    st.markdown(
        """
        <div style="display:grid; grid-template-columns: 3fr 1fr 1.2fr 1.2fr 1.4fr;
                    padding: 0.45rem 1rem; font-size:0.75rem; font-weight:600;
                    text-transform:uppercase; letter-spacing:0.04em; color:#718096;">
            <span>File Name</span>
            <span>Size</span>
            <span>Uploaded</span>
            <span>Status</span>
            <span>Actions</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    for doc in docs:
        with st.container(border=True):
            r1, r2, r3, r4, r5 = st.columns([2.8, 0.9, 1.1, 1.1, 1.5], vertical_alignment="center")
            with r1:
                st.markdown(
                    f"""
                    <div>
                        <div style="font-size:0.89rem; font-weight:600; color:#172033; word-break:break-word;">
                            {html.escape(doc["name"])}
                        </div>
                        <div style="font-size:0.76rem; color:#718096;">
                            {html.escape(doc.get("subject", "General"))} &bull; ~{doc.get("pages", 12)} pages
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            with r2:
                st.markdown(f'<span style="font-size:0.84rem; color:#172033;">{html.escape(doc["size"])}</span>', unsafe_allow_html=True)
            with r3:
                st.markdown(f'<span style="font-size:0.83rem; color:#718096;">{html.escape(doc["upload_date"])}</span>', unsafe_allow_html=True)
            with r4:
                st.markdown(f'<span class="rx-badge-teal">{html.escape(doc["status"])}</span>', unsafe_allow_html=True)
            with r5:
                b1, b2 = st.columns(2, gap="small")
                with b1:
                    is_prev = st.session_state.preview_doc_id == doc["id"]
                    if st.button(
                        "Close" if is_prev else "Preview",
                        key=f"prev_{doc['id']}",
                        use_container_width=True,
                    ):
                        st.session_state.preview_doc_id = None if is_prev else doc["id"]
                        st.rerun()
                with b2:
                    if st.button("Remove", key=f"del_{doc['id']}", use_container_width=True):
                        st.session_state.documents = [
                            item for item in st.session_state.documents if item["id"] != doc["id"]
                        ]
                        if st.session_state.preview_doc_id == doc["id"]:
                            st.session_state.preview_doc_id = None
                        st.rerun()

            if st.session_state.preview_doc_id == doc["id"]:
                st.markdown(
                    f"""
                    <div style="margin-top:0.65rem; padding:0.9rem 1rem; background:#F5F6FA;
                                border:1px solid #E6E9F0; border-radius:8px;">
                        <div style="font-size:0.78rem; font-weight:600; color:#1D8F78; margin-bottom:0.25rem;">
                            DOCUMENT PREVIEW (FRONTEND PLACEHOLDER)
                        </div>
                        <div style="font-size:0.86rem; color:#172033; line-height:1.55;">
                            {html.escape(doc.get("excerpt", "Preview unavailable in demo mode."))}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                p_col1, _ = st.columns([1.6, 4.4])
                with p_col1:
                    if st.button("Study in AI Chat", icon=":material/chat:", key=f"study_{doc['id']}", type="primary"):
                        active_id = st.session_state.active_chat_id
                        if active_id in st.session_state.chats:
                            st.session_state.chats[active_id]["doc_name"] = doc["name"]
                        navigate_to("AI Chat")
                        st.rerun()

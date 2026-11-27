from __future__ import annotations

import html
import streamlit as st

from components.cards import render_topbar


def render_compare() -> None:
    """Render the Document Comparison workspace."""
    render_topbar(
        title="Document Comparison",
        description="Compare two study documents side by side for overlap and key differences",
    )

    doc_names = [d["name"] for d in st.session_state.documents]
    if len(doc_names) < 2:
        doc_names = doc_names + [
            "Operating_Systems_Lecture_04.pdf",
            "Macroeconomics_Monetary_Policy_Notes.pdf",
        ]
        # Preserve uniqueness
        doc_names = list(dict.fromkeys(doc_names))

    with st.container(border=True):
        c1, c2, c3 = st.columns([2.0, 2.0, 1.2], vertical_alignment="bottom")
        with c1:
            idx_a = doc_names.index(st.session_state.compare_doc_a) if st.session_state.compare_doc_a in doc_names else 0
            doc_a = st.selectbox("Document A", options=doc_names, index=idx_a, key="cmp_select_a")
        with c2:
            default_b = 1 if len(doc_names) > 1 else 0
            idx_b = doc_names.index(st.session_state.compare_doc_b) if st.session_state.compare_doc_b in doc_names else default_b
            doc_b = st.selectbox("Document B", options=doc_names, index=idx_b, key="cmp_select_b")
        with c3:
            if st.button("Compare Documents", type="primary", icon=":material/compare_arrows:", key="cmp_run_btn", use_container_width=True):
                if doc_a == doc_b:
                    st.warning("Please choose two different documents to compare.")
                else:
                    st.session_state.compare_doc_a = doc_a
                    st.session_state.compare_doc_b = doc_b
                    st.session_state.compare_done = True
                    st.rerun()

    if not st.session_state.compare_done:
        return

    sel_a = st.session_state.compare_doc_a
    sel_b = st.session_state.compare_doc_b

    st.markdown(
        '<div style="display:flex; justify-content:space-between; align-items:center; margin: 0.4rem 0 0.7rem 0;">'
        '<span style="font-size:0.95rem; font-weight:700; color:#172033;">Comparison Results</span>'
        '<span class="rx-badge-teal">Sample Frontend Comparison</span>'
        "</div>",
        unsafe_allow_html=True,
    )

    # Side-by-side summary header cards
    ov1, ov2 = st.columns(2, gap="medium")
    with ov1:
        st.markdown(
            f"""
            <div class="rx-surface" style="border-top: 3px solid #1D8F78;">
                <div style="font-size:0.74rem; font-weight:700; color:#1D8F78; margin-bottom:0.25rem;">DOCUMENT A</div>
                <div style="font-size:0.95rem; font-weight:600; color:#172033; word-break:break-word;">{html.escape(sel_a)}</div>
                <div style="font-size:0.82rem; color:#718096; margin-top:0.35rem;">
                    Emphasis on foundational mechanisms, core definitions, and structured problem solving.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with ov2:
        st.markdown(
            f"""
            <div class="rx-surface" style="border-top: 3px solid #21A58B;">
                <div style="font-size:0.74rem; font-weight:700; color:#21A58B; margin-bottom:0.25rem;">DOCUMENT B</div>
                <div style="font-size:0.95rem; font-weight:600; color:#172033; word-break:break-word;">{html.escape(sel_b)}</div>
                <div style="font-size:0.82rem; color:#718096; margin-top:0.35rem;">
                    Emphasis on policy/system trade-offs, equilibrium constraints, and comparative examples.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Three Comparison Sections
    r1, r2 = st.columns(2, gap="medium")
    with r1:
        st.markdown(
            """
            <div class="rx-surface">
                <div style="font-size:0.95rem; font-weight:700; color:#172033; margin-bottom:0.55rem;">
                    Common Topics
                </div>
                <ul style="margin:0; padding-left:1.15rem; font-size:0.86rem; color:#172033; line-height:1.65;">
                    <li><strong>Trade-off Analysis:</strong> Both documents evaluate efficiency versus stability under resource constraints.</li>
                    <li><strong>Formal Terminology:</strong> Shared emphasis on precise definitions and boundary assumptions before calculations.</li>
                    <li><strong>Exam Problem Structure:</strong> Both include multi-step analytical scenarios suitable for short-answer review.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with r2:
        st.markdown(
            f"""
            <div class="rx-surface">
                <div style="font-size:0.95rem; font-weight:700; color:#172033; margin-bottom:0.55rem;">
                    Different Topics
                </div>
                <ul style="margin:0; padding-left:1.15rem; font-size:0.86rem; color:#172033; line-height:1.65;">
                    <li><strong>{html.escape(sel_a)}:</strong> Focuses on algorithmic/stepwise execution rules and queue or state transitions.</li>
                    <li><strong>{html.escape(sel_b)}:</strong> Focuses on macro-level transmission effects, curve shifts, and equilibrium behavior.</li>
                    <li><strong>Notation Style:</strong> Document A uses procedural diagrams; Document B relies on comparative static graphs.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown(
        """
        <div class="rx-surface" style="border-left: 4px solid #1D8F78;">
            <div style="font-size:0.95rem; font-weight:700; color:#172033; margin-bottom:0.45rem;">
                Important Observations (Demo Summary)
            </div>
            <p style="font-size:0.86rem; color:#172033; line-height:1.6; margin:0;">
                • <strong>Study Recommendation:</strong> Review Document A's core definitions first, then pair them with Document B's comparative scenarios for high-retention revision.<br/>
                • <strong>Prototype Notice:</strong> These comparison insights are sample frontend placeholders and do not reflect live semantic PDF analysis.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    export_text = (
        f"RogeX — Document Comparison (Sample Frontend Demo)\n"
        f"Document A: {sel_a}\n"
        f"Document B: {sel_b}\n\n"
        "Common Topics:\n"
        "- Trade-off analysis under resource constraints\n"
        "- Formal terminology and boundary assumptions\n\n"
        "Different Topics:\n"
        f"- {sel_a}: Stepwise execution and system state mechanics\n"
        f"- {sel_b}: Equilibrium behavior and comparative scenarios\n"
    )
    st.download_button(
        "Download Comparison Summary (.txt)",
        data=export_text,
        file_name="rogex_document_comparison_demo.txt",
        mime="text/plain",
        key="cmp_download_btn",
    )

from __future__ import annotations

import html
import streamlit as st

from components.cards import render_topbar


PDF_TOOLS: list[tuple[str, str, str]] = [
    ("Merge PDF", "Combine multiple lecture PDFs into one ordered study packet.", ":material/call_merge:"),
    ("Split PDF", "Extract specific page ranges or chapters from a large textbook PDF.", ":material/content_cut:"),
    ("Extract Text", "Pull clean plain text or markdown sections from uploaded PDFs.", ":material/text_snippet:"),
    ("Download PDF", "Prepare an optimized, student-ready copy for offline reading.", ":material/download:"),
]


def _render_tool_panel(tool_name: str, workspace_docs: list[str]) -> None:
    """Render the dedicated frontend workspace for the selected PDF utility."""
    with st.container(border=True):
        st.markdown(
            f"""
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:0.65rem;">
                <div style="font-size:1.05rem; font-weight:700; color:#172033;">{html.escape(tool_name)}</div>
                <span class="rx-badge-teal">Frontend Demo Utility</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if tool_name == "Merge PDF":
            uploaded = st.file_uploader(
                "Upload PDFs to merge",
                type=["pdf"],
                accept_multiple_files=True,
                key="tool_merge_upload",
            )
            selected_ws = st.multiselect(
                "Or include documents from My Documents:",
                options=workspace_docs,
                default=workspace_docs[:2] if len(workspace_docs) >= 2 else workspace_docs,
                key="tool_merge_ws",
            )
            chosen_files = ([f.name for f in uploaded] if uploaded else []) + selected_ws
            output_name = st.text_input("Merged Output Filename", value="Combined_Study_Notes.pdf", key="tool_merge_name")

            if chosen_files:
                st.markdown("**Selected Files Order:** " + " → ".join(f"`{name}`" for name in chosen_files))
            if st.button("Merge Selected PDFs (Demo)", type="primary", icon=":material/call_merge:", key="tool_merge_btn"):
                if len(chosen_files) < 2:
                    st.warning("Select at least two PDF files to preview a merge operation.")
                else:
                    st.session_state.pdf_tool_result = {
                        "tool": "Merge PDF",
                        "summary": f"Demo merge queued for {len(chosen_files)} files into '{output_name}'.",
                        "preview": (
                            f"Output file: {output_name}\n"
                            f"Included sources ({len(chosen_files)}):\n"
                            + "\n".join(f"  {i+1}. {name}" for i, name in enumerate(chosen_files))
                            + "\n\n[Frontend Placeholder: Actual binary PDF merging will be enabled when backend services are connected.]"
                        ),
                    }

        elif tool_name == "Split PDF":
            uploaded = st.file_uploader("Upload a PDF to split", type=["pdf"], accept_multiple_files=False, key="tool_split_upload")
            source_doc = uploaded.name if uploaded else st.selectbox("Or select a workspace PDF:", options=workspace_docs, key="tool_split_ws")
            c1, c2 = st.columns(2)
            with c1:
                start_page = st.number_input("Start Page", min_value=1, max_value=500, value=1, key="tool_split_start")
            with c2:
                end_page = st.number_input("End Page", min_value=1, max_value=500, value=10, key="tool_split_end")

            st.markdown(f"**Selected File:** `{source_doc}` (Pages {start_page}–{end_page})")
            if st.button("Split PDF Range (Demo)", type="primary", icon=":material/content_cut:", key="tool_split_btn"):
                if end_page < start_page:
                    st.warning("End Page must be greater than or equal to Start Page.")
                else:
                    st.session_state.pdf_tool_result = {
                        "tool": "Split PDF",
                        "summary": f"Demo split configured for '{source_doc}' (pages {start_page} to {end_page}).",
                        "preview": (
                            f"Source: {source_doc}\n"
                            f"Extracted range: Pages {start_page}–{end_page}\n"
                            f"Generated demo filename: split_{start_page}_{end_page}_{source_doc}\n\n"
                            "[Frontend Placeholder: Actual page slicing will run in the backend phase.]"
                        ),
                    }

        elif tool_name == "Extract Text":
            uploaded = st.file_uploader("Upload a PDF to extract text", type=["pdf"], accept_multiple_files=False, key="tool_extract_upload")
            source_doc = uploaded.name if uploaded else st.selectbox("Or select a workspace PDF:", options=workspace_docs, key="tool_extract_ws")
            mode = st.radio("Output Format", options=["Clean Plain Text", "Structured Markdown"], horizontal=True, key="tool_extract_mode")
            st.markdown(f"**Selected File:** `{source_doc}`")
            if st.button("Extract Text (Demo)", type="primary", icon=":material/text_snippet:", key="tool_extract_btn"):
                st.session_state.pdf_tool_result = {
                    "tool": "Extract Text",
                    "summary": f"Sample {mode} extraction preview for '{source_doc}'.",
                    "preview": (
                        f"# Extracted Study Preview ({mode})\n"
                        f"Source Document: {source_doc}\n\n"
                        "Section 1 — Introduction & Core Definitions\n"
                        "This is a static frontend preview illustrating how extracted study text will appear "
                        "for copy or markdown export once backend PDF parsing is connected.\n"
                    ),
                }

        elif tool_name == "Download PDF":
            uploaded = st.file_uploader("Upload a PDF to prepare", type=["pdf"], accept_multiple_files=False, key="tool_dl_upload")
            source_doc = uploaded.name if uploaded else st.selectbox("Or select a workspace PDF:", options=workspace_docs, key="tool_dl_ws")
            preset = st.selectbox("Export Preset", options=["Standard Quality", "Compact Mobile Size", "Print Ready"], key="tool_dl_preset")
            st.markdown(f"**Selected File:** `{source_doc}` • Preset: `{preset}`")
            if st.button("Prepare Download Package (Demo)", type="primary", icon=":material/download:", key="tool_dl_btn"):
                st.session_state.pdf_tool_result = {
                    "tool": "Download PDF",
                    "summary": f"Prepared frontend summary manifest for '{source_doc}' ({preset}).",
                    "preview": (
                        f"Document: {source_doc}\n"
                        f"Preset: {preset}\n"
                        "Status: Ready for frontend manifest download.\n"
                        "Note: Demo download provides a sample text summary manifest."
                    ),
                }

    # Result Preview Area
    res = st.session_state.pdf_tool_result
    if res and res.get("tool") == tool_name:
        with st.container(border=True):
            st.markdown(
                f"""
                <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:0.45rem;">
                    <span style="font-size:0.9rem; font-weight:600; color:#172033;">Result Preview</span>
                    <span class="rx-badge-accent">Sample Frontend Output</span>
                </div>
                <div style="font-size:0.84rem; color:#21A58B; font-weight:600; margin-bottom:0.5rem;">
                    {html.escape(res["summary"])}
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.code(res["preview"], language="text")
            st.download_button(
                "Download Sample Output (.txt)",
                data=res["preview"],
                file_name=f"rogex_{tool_name.lower().replace(' ', '_')}_demo.txt",
                mime="text/plain",
                key="tool_dl_sample_txt",
            )


def render_pdf_tools() -> None:
    """Render the four-tool PDF utility workspace."""
    render_topbar(
        title="PDF Tools",
        description="Frontend utility workspace for merging, splitting, extracting, and exporting PDFs",
    )

    cols = st.columns(4, gap="medium")
    for idx, (t_name, t_desc, t_icon) in enumerate(PDF_TOOLS):
        is_active = st.session_state.pdf_tool_active == t_name
        border_style = "border-color:#1D8F78; background-color:#FBF9F3;" if is_active else ""
        with cols[idx]:
            st.markdown(
                f"""
                <div class="rx-feature-card" style="min-height:138px; {border_style}">
                    <div>
                        <div class="rx-feature-title">{html.escape(t_name)}</div>
                        <p class="rx-feature-desc" style="font-size:0.82rem;">{html.escape(t_desc)}</p>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button(
                "Active Tool" if is_active else f"Open {t_name}",
                icon=t_icon,
                type="primary" if is_active else "secondary",
                key=f"pdf_tool_card_{t_name}",
                use_container_width=True,
            ):
                st.session_state.pdf_tool_active = t_name
                st.rerun()

    st.markdown('<div style="height:0.65rem;"></div>', unsafe_allow_html=True)
    workspace_docs = [d["name"] for d in st.session_state.documents] or ["Sample_Lecture_Notes.pdf"]
    _render_tool_panel(st.session_state.pdf_tool_active, workspace_docs)

from __future__ import annotations

from datetime import datetime
import html
import streamlit as st

from components.cards import render_empty_state, render_topbar


SUBJECT_OPTIONS = ["Computer Science", "Chemistry", "Economics", "Mathematics", "Biology", "Physics", "General"]


def render_notes() -> None:
    """Render the Smart Notes organization and editing workspace."""
    render_topbar(
        title="Smart Notes",
        description="Organize, edit, filter, and download structured study notes",
    )

    # Search, subject filter, and Create New Note button
    c1, c2, c3 = st.columns([2.4, 1.5, 1.3], vertical_alignment="center")
    with c1:
        search_query = st.text_input(
            "Search notes",
            placeholder="Search by note title or keyword...",
            label_visibility="collapsed",
            key="notes_search",
        )
    with c2:
        existing_subjects = sorted({n["subject"] for n in st.session_state.notes})
        subject_filter = st.selectbox(
            "Filter subject",
            options=["All Subjects"] + existing_subjects,
            label_visibility="collapsed",
            key="notes_subject_filter",
        )
    with c3:
        if st.button("+ Create New Note", type="primary", key="notes_create_btn", use_container_width=True):
            st.session_state.creating_note = True
            st.rerun()

    filtered_notes = st.session_state.notes
    if subject_filter != "All Subjects":
        filtered_notes = [n for n in filtered_notes if n["subject"] == subject_filter]
    if search_query.strip():
        q = search_query.strip().lower()
        filtered_notes = [
            n
            for n in filtered_notes
            if q in n["title"].lower() or q in n["content"].lower() or q in n["subject"].lower()
        ]

    left_col, right_col = st.columns([1.85, 2.65], gap="large")

    # Left column: Notes Cards
    with left_col:
        st.markdown(
            f'<div style="font-size:0.84rem; font-weight:600; color:#718096; margin-bottom:0.55rem;">'
            f"Saved Notes ({len(filtered_notes)})</div>",
            unsafe_allow_html=True,
        )
        if not filtered_notes:
            render_empty_state(
                "No notes match your filter",
                "Adjust your search term or click '+ Create New Note' to add a study note.",
            )
        else:
            for note in filtered_notes:
                is_selected = (
                    not st.session_state.creating_note
                    and st.session_state.selected_note_id == note["id"]
                )
                card_cls = "rx-note-card rx-note-card-selected" if is_selected else "rx-note-card"
                preview_raw = note["content"].replace("#", "").replace("*", "").replace("\n", " ").strip()
                preview = preview_raw[:95] + ("..." if len(preview_raw) > 95 else "")
                st.markdown(
                    f"""
                    <div class="{card_cls}">
                        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:0.35rem;">
                            <span class="rx-badge-accent">{html.escape(note["subject"])}</span>
                            <span style="font-size:0.73rem; color:#718096;">Edited {html.escape(note["last_edited"])}</span>
                        </div>
                        <div style="font-size:0.93rem; font-weight:600; color:#172033; margin-bottom:0.25rem;">
                            {html.escape(note["title"])}
                        </div>
                        <div style="font-size:0.81rem; color:#718096; line-height:1.45;">
                            {html.escape(preview)}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                if st.button(
                    "Editing Now" if is_selected else "Open Note",
                    key=f"open_note_{note['id']}",
                    use_container_width=True,
                ):
                    st.session_state.creating_note = False
                    st.session_state.selected_note_id = note["id"]
                    st.rerun()

    # Right column: Create or Edit Note
    with right_col:
        if st.session_state.creating_note:
            with st.container(border=True):
                st.markdown("#### Create New Study Note")
                new_title = st.text_input("Note Title", placeholder="e.g., Data Structures: AVL Tree Rotations", key="new_note_title")
                new_subject = st.selectbox("Subject / Category", options=SUBJECT_OPTIONS, key="new_note_subject")
                new_content = st.text_area(
                    "Note Content (Markdown supported)",
                    height=240,
                    placeholder="Write key concepts, formulas, or exam summaries...",
                    key="new_note_body",
                )
                b1, b2 = st.columns(2)
                with b1:
                    if st.button("Save New Note", type="primary", key="save_new_note_btn", use_container_width=True):
                        if new_title.strip():
                            new_id = f"note_{len(st.session_state.notes) + 1}_{abs(hash(new_title)) % 10000}"
                            st.session_state.notes.insert(
                                0,
                                {
                                    "id": new_id,
                                    "title": new_title.strip(),
                                    "subject": new_subject,
                                    "last_edited": datetime.now().strftime("%b %d, %Y"),
                                    "content": new_content.strip() or "No content yet.",
                                },
                            )
                            st.session_state.selected_note_id = new_id
                            st.session_state.creating_note = False
                            st.success("Note created.")
                            st.rerun()
                        else:
                            st.warning("Please enter a note title before saving.")
                with b2:
                    if st.button("Cancel", key="cancel_new_note_btn", use_container_width=True):
                        st.session_state.creating_note = False
                        st.rerun()
        else:
            selected_note = next(
                (n for n in st.session_state.notes if n["id"] == st.session_state.selected_note_id),
                st.session_state.notes[0] if st.session_state.notes else None,
            )
            if not selected_note:
                render_empty_state(
                    "No note selected",
                    "Create a new note or choose one from the list on the left.",
                )
            else:
                with st.container(border=True):
                    st.markdown(
                        f'<div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:0.4rem;">'
                        f'<span class="rx-badge-accent">{html.escape(selected_note["subject"])}</span>'
                        f'<span style="font-size:0.78rem; color:#718096;">Last edited: {html.escape(selected_note["last_edited"])}</span>'
                        f"</div>",
                        unsafe_allow_html=True,
                    )
                    edit_title = st.text_input(
                        "Title",
                        value=selected_note["title"],
                        key=f"edit_title_{selected_note['id']}",
                    )
                    subj_idx = (
                        SUBJECT_OPTIONS.index(selected_note["subject"])
                        if selected_note["subject"] in SUBJECT_OPTIONS
                        else 0
                    )
                    edit_subject = st.selectbox(
                        "Subject",
                        options=SUBJECT_OPTIONS,
                        index=subj_idx,
                        key=f"edit_subj_{selected_note['id']}",
                    )
                    edit_content = st.text_area(
                        "Editable Note Area",
                        value=selected_note["content"],
                        height=250,
                        key=f"edit_body_{selected_note['id']}",
                    )

                    a1, a2, a3 = st.columns([1.2, 1.3, 1.0])
                    with a1:
                        if st.button("Save Changes", type="primary", key=f"save_{selected_note['id']}", use_container_width=True):
                            selected_note["title"] = edit_title.strip() or selected_note["title"]
                            selected_note["subject"] = edit_subject
                            selected_note["content"] = edit_content
                            selected_note["last_edited"] = datetime.now().strftime("%b %d, %Y")
                            st.success("Note changes saved to session.")
                            st.rerun()
                    with a2:
                        download_payload = (
                            f"# {edit_title}\n"
                            f"Subject: {edit_subject}\n"
                            f"Last Edited: {selected_note['last_edited']}\n\n"
                            f"{edit_content}\n"
                        )
                        safe_filename = "_".join(edit_title.lower().split())[:40] or "study_note"
                        st.download_button(
                            "Download Note",
                            data=download_payload,
                            file_name=f"{safe_filename}.md",
                            mime="text/markdown",
                            key=f"dl_{selected_note['id']}",
                            use_container_width=True,
                        )
                    with a3:
                        if st.button("Delete", key=f"del_note_{selected_note['id']}", use_container_width=True):
                            st.session_state.notes = [
                                n for n in st.session_state.notes if n["id"] != selected_note["id"]
                            ]
                            st.session_state.selected_note_id = (
                                st.session_state.notes[0]["id"] if st.session_state.notes else None
                            )
                            st.rerun()

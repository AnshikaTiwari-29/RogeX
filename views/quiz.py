from __future__ import annotations

import copy
import html
import streamlit as st

from components.cards import render_topbar
from components.state import SAMPLE_QUIZ_BANK


def _build_demo_quiz(subject: str, q_type: str, count: int) -> list[dict]:
    """Select static demo questions filtered by subject and question type."""
    bank = copy.deepcopy(SAMPLE_QUIZ_BANK.get(subject, SAMPLE_QUIZ_BANK["Computer Science"]))
    if q_type == "MCQ":
        filtered = [q for q in bank if q["type"] == "MCQ"]
    elif q_type == "Short Answer":
        filtered = [q for q in bank if q["type"] == "Short Answer"]
    else:
        filtered = bank

    if not filtered:
        filtered = bank
    # Pad cleanly if requested count exceeds filtered list length in static bank
    result: list[dict] = []
    idx = 0
    while len(result) < count:
        item = copy.deepcopy(filtered[idx % len(filtered)])
        result.append(item)
        idx += 1
    return result[:count]


def render_quiz() -> None:
    """Render the interactive Quiz Generator workspace."""
    render_topbar(
        title="Quiz Generator",
        description="Configure practice quizzes and test comprehension with sample questions",
    )

    doc_options = [d["name"] for d in st.session_state.documents] or ["No PDF uploaded (Demo)"]
    subjects = list(SAMPLE_QUIZ_BANK.keys())

    # Configuration Card
    with st.container(border=True):
        st.markdown(
            '<div style="font-size:0.95rem; font-weight:600; color:#172033; margin-bottom:0.55rem;">'
            "Quiz Configuration</div>",
            unsafe_allow_html=True,
        )
        c1, c2, c3 = st.columns([1.8, 1.3, 1.0])
        with c1:
            sel_doc = st.selectbox("Select Uploaded Document", options=doc_options, key="quiz_cfg_doc")
        with c2:
            sel_subj = st.selectbox(
                "Select Subject",
                options=subjects,
                index=subjects.index(st.session_state.quiz_subject)
                if st.session_state.quiz_subject in subjects
                else 0,
                key="quiz_cfg_subj",
            )
        with c3:
            sel_count = st.selectbox("Number of Questions", options=[3, 4, 5], index=2, key="quiz_cfg_count")

        c4, c5, c6 = st.columns([1.5, 1.5, 1.2], vertical_alignment="bottom")
        with c4:
            sel_diff = st.radio(
                "Difficulty",
                options=["Easy", "Medium", "Hard"],
                index=["Easy", "Medium", "Hard"].index(st.session_state.quiz_difficulty),
                horizontal=True,
                key="quiz_cfg_diff",
            )
        with c5:
            sel_type = st.radio(
                "Question Type",
                options=["MCQ", "Short Answer", "Mixed"],
                index=["MCQ", "Short Answer", "Mixed"].index(st.session_state.quiz_type),
                horizontal=True,
                key="quiz_cfg_type",
            )
        with c6:
            if st.button("Generate Quiz", type="primary", icon=":material/auto_awesome:", key="quiz_gen_btn", use_container_width=True):
                st.session_state.quiz_doc = sel_doc
                st.session_state.quiz_subject = sel_subj
                st.session_state.quiz_difficulty = sel_diff
                st.session_state.quiz_type = sel_type
                st.session_state.quiz_questions = _build_demo_quiz(sel_subj, sel_type, sel_count)
                st.session_state.quiz_index = 0
                st.session_state.quiz_answers = {}
                st.session_state.quiz_submitted = {}
                st.session_state.quiz_generated = True
                st.toast("Loaded static sample quiz questions.")
                st.rerun()

    questions = st.session_state.quiz_questions
    if not questions:
        return

    total_q = len(questions)
    q_idx = min(st.session_state.quiz_index, total_q - 1)
    q_item = questions[q_idx]

    left_col, right_col = st.columns([2.35, 1.15], gap="large")

    # Left: Active Question Preview
    with left_col:
        with st.container(border=True):
            st.markdown(
                f"""
                <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:0.5rem; margin-bottom:0.75rem;">
                    <span style="font-size:0.85rem; font-weight:700; color:#1D8F78;">
                        Question {q_idx + 1} of {total_q}
                    </span>
                    <div style="display:flex; gap:0.4rem; flex-wrap:wrap;">
                        <span class="rx-badge-neutral">{html.escape(st.session_state.quiz_subject)}</span>
                        <span class="rx-badge-accent">{html.escape(st.session_state.quiz_difficulty)}</span>
                        <span class="rx-badge-teal">Demo Question ({html.escape(q_item["type"])})</span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.progress((q_idx + 1) / total_q)
            st.markdown(
                f'<div style="font-size:1.05rem; font-weight:600; color:#172033; line-height:1.5; margin:0.65rem 0 0.85rem 0;">'
                f'{html.escape(q_item["question"])}</div>',
                unsafe_allow_html=True,
            )

            submitted = st.session_state.quiz_submitted.get(q_idx, False)

            if q_item["type"] == "MCQ":
                prev_ans = st.session_state.quiz_answers.get(q_idx)
                options = q_item["options"]
                default_idx = options.index(prev_ans) if prev_ans in options else None
                choice = st.radio(
                    "Choose one option:",
                    options=options,
                    index=default_idx,
                    key=f"quiz_opt_{q_idx}_{total_q}_{st.session_state.quiz_subject}",
                    disabled=submitted,
                )
                if choice is not None and not submitted:
                    st.session_state.quiz_answers[q_idx] = choice
            else:
                prev_text = st.session_state.quiz_answers.get(q_idx, "")
                ans_text = st.text_area(
                    "Your Short Answer:",
                    value=prev_text,
                    height=110,
                    placeholder="Type your response here before revealing the sample rubric answer...",
                    key=f"quiz_short_{q_idx}_{total_q}_{st.session_state.quiz_subject}",
                    disabled=submitted,
                )
                if not submitted:
                    st.session_state.quiz_answers[q_idx] = ans_text

            b1, b2, b3 = st.columns([1.1, 1.3, 1.1])
            with b1:
                if st.button("Previous", icon=":material/arrow_back:", disabled=(q_idx == 0), key="quiz_prev_btn", use_container_width=True):
                    st.session_state.quiz_index = max(0, q_idx - 1)
                    st.rerun()
            with b2:
                if st.button(
                    "Submitted" if submitted else "Submit Answer",
                    type="primary",
                    disabled=submitted,
                    key="quiz_submit_btn",
                    use_container_width=True,
                ):
                    if q_item["type"] == "MCQ" and q_idx not in st.session_state.quiz_answers:
                        st.warning("Select one of the four options before submitting.")
                    else:
                        st.session_state.quiz_submitted[q_idx] = True
                        st.rerun()
            with b3:
                if st.button(
                    "Next Question",
                    icon=":material/arrow_forward:",
                    disabled=(q_idx >= total_q - 1),
                    key="quiz_next_btn",
                    use_container_width=True,
                ):
                    st.session_state.quiz_index = min(total_q - 1, q_idx + 1)
                    st.rerun()

            if submitted:
                st.markdown('<div style="height:0.5rem;"></div>', unsafe_allow_html=True)
                if q_item["type"] == "MCQ":
                    user_choice = st.session_state.quiz_answers.get(q_idx)
                    if user_choice == q_item["answer"]:
                        st.success(f"Correct! {q_item['explanation']}")
                    else:
                        st.error(f"Incorrect. Correct answer: {q_item['answer']} — {q_item['explanation']}")
                else:
                    st.info(
                        f"**Sample Rubric Answer:** {q_item['sample_answer']}\n\n"
                        f"**Note:** {q_item['explanation']}"
                    )

    # Right: Score Summary
    with right_col:
        submitted_count = sum(1 for k, v in st.session_state.quiz_submitted.items() if v)
        mcq_indices = [i for i, q in enumerate(questions) if q["type"] == "MCQ"]
        mcq_submitted = [i for i in mcq_indices if st.session_state.quiz_submitted.get(i)]
        mcq_correct = sum(
            1 for i in mcq_submitted if st.session_state.quiz_answers.get(i) == questions[i]["answer"]
        )
        accuracy = int((mcq_correct / len(mcq_submitted)) * 100) if mcq_submitted else 0

        with st.container(border=True):
            st.markdown(
                f"""
                <div>
                    <div style="font-size:0.95rem; font-weight:700; color:#172033; margin-bottom:0.2rem;">
                        Score Summary
                    </div>
                    <div style="font-size:0.78rem; color:#718096; margin-bottom:0.85rem;">
                        Source: {html.escape(st.session_state.quiz_doc)}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.metric("Questions Submitted", f"{submitted_count} / {total_q}")
            st.metric("MCQ Score", f"{mcq_correct} / {len(mcq_submitted)}" if mcq_submitted else "0 / 0")
            st.metric("Accuracy", f"{accuracy}%")

            st.markdown(
                '<div style="font-size:0.75rem; color:#718096; margin: 0.65rem 0;">'
                "Static demo questions for frontend preview."
                "</div>",
                unsafe_allow_html=True,
            )
            if st.button("Retake Quiz", icon=":material/replay:", key="quiz_retake_btn", use_container_width=True):
                st.session_state.quiz_index = 0
                st.session_state.quiz_answers = {}
                st.session_state.quiz_submitted = {}
                st.rerun()

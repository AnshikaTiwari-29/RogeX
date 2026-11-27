from __future__ import annotations

import html
import streamlit as st


SUGGESTED_PROMPTS: list[str] = [
    "Summarize my uploaded PDF.",
    "Explain this topic in simple language.",
    "Give me important exam questions.",
    "Extract important definitions.",
    "Generate MCQs from my notes.",
]


def get_demo_response(prompt: str, doc_name: str) -> str:
    """Return a clearly labelled frontend sample response based on the prompt."""
    q = prompt.lower()
    doc_label = doc_name if doc_name else "your selected PDF"

    if "summar" in q:
        return (
            f"**[Sample Demo Summary — {doc_label}]**\n\n"
            "- **Core Theme:** Introduces the foundational concepts, formal definitions, and practical trade-offs covered in the uploaded lecture packet.\n"
            "- **Key Sections:**\n"
            "  1. *Conceptual Framework:* Establishes terminology and core theoretical assumptions.\n"
            "  2. *Mechanism & Analysis:* Walks through step-by-step worked examples and edge cases.\n"
            "  3. *Exam Takeaways:* Highlights comparison tables and problem-solving heuristics.\n\n"
            "*Frontend prototype notice: This is sample placeholder output; no live AI model was called.*"
        )

    if "simple" in q or "explain" in q:
        return (
            f"**[Sample Demo Explanation — {doc_label}]**\n\n"
            "Here is a plain-language breakdown:\n\n"
            "1. **The Big Idea:** Instead of memorizing formulas right away, think of the system as balancing *speed* against *resource efficiency*.\n"
            "2. **Everyday Analogy:** Picture a busy campus print station—short single-page jobs finish quickly when prioritized, whereas one massive 200-page thesis blocks everyone behind it.\n"
            "3. **Why It Matters for Exams:** Questions usually ask you to predict what happens when a constraint changes (e.g., smaller batch size or higher demand).\n\n"
            "*Frontend prototype notice: This is sample placeholder output; no live AI model was called.*"
        )

    if "exam" in q or ("question" in q and "mcq" not in q):
        return (
            f"**[Sample Demo Exam Questions — {doc_label}]**\n\n"
            "1. **Conceptual (5 Marks):** Define the primary mechanism discussed in Section 2 and state two practical limitations.\n"
            "2. **Analytical (8 Marks):** Compare the two main approaches presented in your document using a structured pros-and-cons table.\n"
            "3. **Application (10 Marks):** Given a constrained scenario, determine the optimal parameter choice and justify your reasoning step by step.\n\n"
            "*Frontend prototype notice: This is sample placeholder output; no live AI model was called.*"
        )

    if "definition" in q or "extract" in q:
        return (
            f"**[Sample Demo Extracted Definitions — {doc_label}]**\n\n"
            "- **Throughput:** Total units of work or reactions completed per unit of time.\n"
            "- **Latency / Response Time:** Elapsed interval between an initial trigger and the first observable output.\n"
            "- **Equilibrium State:** Condition in which competing rates or forces balance with zero net drift.\n"
            "- **Boundary Condition:** Constraints applied at system limits that determine valid solution paths.\n\n"
            "*Frontend prototype notice: This is sample placeholder output; no live AI model was called.*"
        )

    if "mcq" in q or "quiz" in q:
        return (
            f"**[Sample Demo Practice MCQs — {doc_label}]**\n\n"
            "**Q1.** Which factor most directly governs efficiency in the primary model?\n"
            "- A) Initial label naming\n"
            "- B) Balance between overhead and step size *(Sample Correct)*\n"
            "- C) File format metadata\n"
            "- D) Static memory allocation only\n\n"
            "**Q2.** What is the recommended first step when analyzing a multi-stage problem?\n"
            "- A) Skip boundary checks\n"
            "- B) Identify known constraints and rate-limiting steps *(Sample Correct)*\n"
            "- C) Assume constant output\n"
            "- D) Ignore intermediate states\n\n"
            "*Tip: Open the **Quiz Generator** page from the sidebar for an interactive scored quiz.*"
        )

    return (
        f"**[Sample Demo Response — {doc_label}]**\n\n"
        f"You asked: *\"{prompt}\"*\n\n"
        "In a connected production version, RogeX would retrieve the exact passages from your PDF and synthesize a cited academic answer. "
        "In this frontend prototype, you can test suggested prompts, switch document contexts, copy responses, and start new sessions.\n\n"
        "*Frontend prototype notice: This is sample placeholder output; no live AI model was called.*"
    )


def render_chat_message(msg: dict, msg_idx: int, chat_id: str) -> None:
    """Render an individual User or RogeX message with timestamp and copy action."""
    role = msg["role"]
    ts = html.escape(msg.get("timestamp", ""))
    content = msg.get("content", "")

    if role == "user":
        safe_text = html.escape(content).replace("\n", "<br/>")
        st.markdown(
            f"""
            <div class="rx-msg-card-user">
                <div class="rx-msg-meta">
                    <span class="rx-msg-author">You</span>
                    <span>{ts}</span>
                </div>
                <div class="rx-msg-body">{safe_text}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        with st.container(border=True):
            st.markdown(
                f"""
                <div class="rx-msg-meta" style="margin-bottom: 0.5rem;">
                    <span class="rx-msg-author">
                        RogeX
                        <span class="rx-badge-teal">Sample Response</span>
                    </span>
                    <span>{ts}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.markdown(content)
            copy_key = f"{chat_id}_{msg_idx}"
            is_copied = st.session_state.copied_msg_key == copy_key
            c1, _ = st.columns([1.4, 5.6])
            with c1:
                if st.button(
                    "Hide copy box" if is_copied else "Copy response",
                    icon=":material/content_copy:",
                    key=f"copy_btn_{copy_key}",
                ):
                    st.session_state.copied_msg_key = None if is_copied else copy_key
                    if not is_copied:
                        st.toast("Response opened in copyable block.")
                    st.rerun()
            if is_copied:
                st.code(content, language="markdown")

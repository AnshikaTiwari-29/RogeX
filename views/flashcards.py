from __future__ import annotations

import html
import random
import streamlit as st

from components.cards import render_topbar
from components.state import SAMPLE_FLASHCARD_DECKS


def _switch_deck(deck_name: str) -> None:
    """Reset card index and ordering when changing flashcard decks."""
    st.session_state.fc_deck = deck_name
    st.session_state.fc_index = 0
    st.session_state.fc_flipped = False
    st.session_state.fc_order = list(range(len(SAMPLE_FLASHCARD_DECKS[deck_name]["cards"])))
    st.session_state.fc_reviewed = set()


def render_flashcards() -> None:
    """Render the interactive Flashcards revision workspace."""
    render_topbar(
        title="Flashcards",
        description="Active recall decks with flip, progress tracking, and shuffle controls",
    )

    all_subjects = sorted({d["subject"] for d in SAMPLE_FLASHCARD_DECKS.values()})
    c1, c2, c3 = st.columns([1.3, 1.9, 1.0], vertical_alignment="bottom")
    with c1:
        subj_filter = st.selectbox("Subject Category", options=["All Subjects"] + all_subjects, key="fc_subj_filter")

    available_decks = [
        name
        for name, info in SAMPLE_FLASHCARD_DECKS.items()
        if subj_filter == "All Subjects" or info["subject"] == subj_filter
    ]
    if st.session_state.fc_deck not in available_decks:
        _switch_deck(available_decks[0])

    with c2:
        selected_deck = st.selectbox(
            "Flashcard Deck",
            options=available_decks,
            index=available_decks.index(st.session_state.fc_deck),
            key="fc_deck_select",
        )
        if selected_deck != st.session_state.fc_deck:
            _switch_deck(selected_deck)
            st.rerun()

    with c3:
        if st.button("Shuffle Deck", icon=":material/shuffle:", key="fc_shuffle_btn", use_container_width=True):
            order = list(range(len(SAMPLE_FLASHCARD_DECKS[selected_deck]["cards"])))
            random.shuffle(order)
            st.session_state.fc_order = order
            st.session_state.fc_index = 0
            st.session_state.fc_flipped = False
            st.toast("Flashcard deck shuffled.")
            st.rerun()

    deck_info = SAMPLE_FLASHCARD_DECKS[selected_deck]
    cards = deck_info["cards"]
    order = st.session_state.fc_order
    if len(order) != len(cards):
        order = list(range(len(cards)))
        st.session_state.fc_order = order

    total = len(cards)
    pos = min(st.session_state.fc_index, total - 1)
    card_id = order[pos]
    card = cards[card_id]
    is_flipped = st.session_state.fc_flipped
    reviewed_count = len(st.session_state.fc_reviewed)

    # Progress indicator
    st.markdown(
        f"""
        <div style="display:flex; justify-content:space-between; align-items:center; margin-top:0.5rem;">
            <span style="font-size:0.85rem; font-weight:600; color:#172033;">
                Card {pos + 1} of {total}
                <span class="rx-badge-accent" style="margin-left:0.4rem;">{html.escape(deck_info["subject"])}</span>
            </span>
            <span style="font-size:0.81rem; color:#718096;">
                Reviewed: {reviewed_count} / {total} &bull; Sample Study Deck
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.progress((pos + 1) / total)

    # Flashcard Front / Back Surface
    box_class = "rx-flashcard-box rx-flashcard-box-back" if is_flipped else "rx-flashcard-box"
    side_label = "BACK • ANSWER / EXPLANATION" if is_flipped else "FRONT • QUESTION / TERM"
    side_text = card["back"] if is_flipped else card["front"]

    st.markdown(
        f"""
        <div class="{box_class}">
            <div class="rx-flashcard-side">{side_label}</div>
            <div class="rx-flashcard-content">{html.escape(side_text)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Navigation and Flip Controls
    b1, b2, b3, b4 = st.columns([1.0, 1.4, 1.1, 1.0], gap="small")
    with b1:
        if st.button("Previous", icon=":material/arrow_back:", disabled=(pos == 0), key="fc_prev_btn", use_container_width=True):
            st.session_state.fc_index = max(0, pos - 1)
            st.session_state.fc_flipped = False
            st.rerun()
    with b2:
        if st.button(
            "Show Question" if is_flipped else "Flip Card",
            icon=":material/flip:",
            type="primary",
            key="fc_flip_btn",
            use_container_width=True,
        ):
            st.session_state.fc_flipped = not is_flipped
            st.rerun()
    with b3:
        is_rev = card_id in st.session_state.fc_reviewed
        if st.button(
            "Reviewed" if is_rev else "Mark Reviewed",
            icon=":material/check_circle:",
            key="fc_rev_btn",
            use_container_width=True,
        ):
            if is_rev:
                st.session_state.fc_reviewed.discard(card_id)
            else:
                st.session_state.fc_reviewed.add(card_id)
            st.rerun()
    with b4:
        if st.button("Next", icon=":material/arrow_forward:", disabled=(pos >= total - 1), key="fc_next_btn", use_container_width=True):
            st.session_state.fc_index = min(total - 1, pos + 1)
            st.session_state.fc_flipped = False
            st.rerun()

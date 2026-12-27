from __future__ import annotations

import html
import streamlit as st
from components.state import create_new_chat, navigate_to


def render_topbar(
    title: str,
    description: str,
    action_label: str | None = None,
    action_page: str | None = None,
    action_key: str = "topbar_action",
) -> None:
    """Render the consistent top header bar inside the main workspace."""
    safe_title = html.escape(title)
    safe_desc = html.escape(description)
    col_left, col_right = st.columns([3.2, 1.5], vertical_alignment="center")
    with col_left:
        st.markdown(
            f"""
            <div style="padding: 0.15rem 0 0.35rem 0;">
                <div class="rx-topbar-title">{safe_title}</div>
                <div class="rx-topbar-desc">{safe_desc}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col_right:
        r1, r2 = st.columns([1.2, 1.0], vertical_alignment="center")
        with r1:
            if action_label and action_page:
                if st.button(action_label, key=action_key, type="primary", use_container_width=True):
                    if action_page == "__NEW_CHAT__":
                        create_new_chat()
                    else:
                        navigate_to(action_page)
                    st.rerun()
            else:
                st.markdown(
                    '<div style="display:flex;justify-content:flex-end;">'
                    '<span class="rx-demo-pill">Frontend Demo</span>'
                    "</div>",
                    unsafe_allow_html=True,
                )
        with r2:
            st.markdown(
                """
                <div style="display:flex; justify-content:flex-end;">
                    <div class="rx-user-chip">
                        <div class="rx-user-chip-avatar">AR</div>
                        <span class="rx-user-chip-name">Aarav R.</span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown(
        '<hr style="margin: 0.4rem 0 1.25rem 0; border-color: #E6E9F0;" />',
        unsafe_allow_html=True,
    )


def render_feature_card(
    title: str,
    description: str,
    icon_glyph: str,
    button_label: str,
    key: str,
    target_page: str,
    preset_prompt: str | None = None,
) -> None:
    """Render a Home page feature card with hover styling and clickable navigation."""
    safe_title = html.escape(title)
    safe_desc = html.escape(description)
    safe_icon = html.escape(html.unescape(icon_glyph))

    st.markdown(
        f"""
        <div class="rx-feature-card">
            <div>
                <div class="rx-feature-icon-box">{safe_icon}</div>
                <div class="rx-feature-title">{safe_title}</div>
                <p class="rx-feature-desc">{safe_desc}</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown('<div class="rx-card-action">', unsafe_allow_html=True)
    if st.button(button_label, key=key, use_container_width=True):
        if preset_prompt:
            create_new_chat(initial_prompt=preset_prompt)
        else:
            navigate_to(target_page)
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)


def render_stat_card(label: str, value: str, tag: str = "Sample Metric") -> None:
    """Render a clean demo statistics card."""
    st.markdown(
        f"""
        <div class="rx-stat-card">
            <div class="rx-stat-label">{html.escape(label)}</div>
            <div class="rx-stat-value">{html.escape(value)}</div>
            <span class="rx-stat-tag">{html.escape(tag)}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_empty_state(title: str, description: str) -> None:
    """Render a clean, minimal empty state box."""
    st.markdown(
        f"""
        <div class="rx-empty-state">
            <div class="rx-empty-title">{html.escape(title)}</div>
            <div class="rx-empty-desc">{html.escape(description)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

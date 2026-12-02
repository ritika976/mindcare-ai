import sys
import uuid
from pathlib import Path
import streamlit as st

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from frontend.utils.theme import inject_serene_light_theme
from frontend.views.core_pages import (
    render_home_page,
    render_chat_page,
    render_crisis_sos_page,
    render_mood_tracker_page,
    render_mindfulness_page,
)
from frontend.views.management_pages import (
    render_emotion_analytics_page,
    render_memory_vault_page,
    render_safety_ethics_page,
    render_emergency_contacts_page,
    render_settings_status_page,
)

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="MindCare AI — Warm Sanctuary",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed",
)

inject_serene_light_theme()

# --- SESSION STATE ---
if "session_uuid" not in st.session_state:
    st.session_state.session_uuid = str(uuid.uuid4())
if "username" not in st.session_state:
    st.session_state.username = "guest"

PAGES = [
    ("1. 🏠 Home & Disclaimer", "🏠 Home"),
    ("2. 💬 MindCare Chat", "💬 Companion"),
    ("3. 🚨 Crisis Support (SOS)", "🚨 Crisis help"),
    ("4. 📊 Daily Mood Tracker", "📊 Mood journal"),
    ("5. 🌬️ Wellness & Mindfulness", "🌬️ Breathwork"),
    ("6. 📈 Emotion Analytics", "📈 Insights"),
    ("7. 🔒 Memory & Privacy Vault", "🔒 Memory"),
    ("8. 🛡️ Safety & Ethics Center", "🛡️ Safety"),
    ("9. 📞 Emergency Contacts", "📞 Contacts"),
    ("10. ⚙️ Settings & System Status", "⚙️ Settings"),
]


def _navigate_from_mobile() -> None:
    selected_label = st.session_state.mobile_navigation
    for page_id, label in PAGES:
        if label == selected_label:
            st.session_state.active_page = page_id
            return


if "active_page" not in st.session_state:
    st.session_state.active_page = PAGES[0][0]
active_label = next(label for page_id, label in PAGES if page_id == st.session_state.active_page)
if st.session_state.get("mobile_navigation") != active_label:
    st.session_state.mobile_navigation = active_label

# --- TOP FLOATING NAVBAR ---
top_l, top_r = st.columns([3.8, 1])
with top_l:
    st.markdown("""
    <div class="editorial-topbar">
        <div class="brand-lockup">
            <div class="brand-emblem">🌿</div>
            <div>
                <div class="brand-wordmark">MindCare AI</div>
                <div class="brand-sub">A space to pause, reflect & reset</div>
            </div>
        </div>
        <div style="display:flex; align-items:center; gap:10px; flex-wrap:wrap;">
            <span class="sos-chip">🚨 Tele-MANAS 14416 • SOS 112</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

with top_r:
    with st.popover(f"👤 {st.session_state.username}", width="stretch"):
        st.caption("Local profile identifier for mood logs, contacts, and opt-in memory:")
        new_user = st.text_input("Profile Name", value=st.session_state.username)
        if new_user.strip() and new_user.strip() != st.session_state.username:
            st.session_state.username = new_user.strip()
            st.rerun()

st.markdown(
    '<div class="nav-caption">YOUR SPACE <span>Choose what feels right for you</span></div>',
    unsafe_allow_html=True,
)

with st.container(key="desktop_navigation"):
    row1 = st.columns(5)
    for idx, (page_id, label) in enumerate(PAGES[:5]):
        btn_type = "primary" if st.session_state.active_page == page_id else "secondary"
        if row1[idx].button(label, key=f"nav_{idx}", type=btn_type, width="stretch"):
            st.session_state.active_page = page_id
            st.session_state.mobile_navigation = label
            st.rerun()

    row2 = st.columns(5)
    for idx, (page_id, label) in enumerate(PAGES[5:]):
        btn_type = "primary" if st.session_state.active_page == page_id else "secondary"
        if row2[idx].button(label, key=f"nav_{idx+5}", type=btn_type, width="stretch"):
            st.session_state.active_page = page_id
            st.session_state.mobile_navigation = label
            st.rerun()

with st.container(key="mobile_nav_container"):
    st.selectbox(
        "Navigate to a page",
        [label for _, label in PAGES],
        key="mobile_navigation",
        label_visibility="collapsed",
        on_change=_navigate_from_mobile,
    )

st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)

# --- RENDER ACTIVE PAGE ---
active = st.session_state.active_page
username = st.session_state.username.strip() or "guest"
session_uuid = st.session_state.session_uuid

if active.startswith("1."):
    render_home_page()
elif active.startswith("2."):
    render_chat_page(username=username, session_uuid=session_uuid)
elif active.startswith("3."):
    render_crisis_sos_page()
elif active.startswith("4."):
    render_mood_tracker_page(username=username)
elif active.startswith("5."):
    render_mindfulness_page()
elif active.startswith("6."):
    render_emotion_analytics_page(username=username)
elif active.startswith("7."):
    render_memory_vault_page(username=username)
elif active.startswith("8."):
    render_safety_ethics_page()
elif active.startswith("9."):
    render_emergency_contacts_page(username=username)
elif active.startswith("10."):
    render_settings_status_page(username=username)

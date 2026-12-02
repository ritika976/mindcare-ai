from datetime import datetime
import streamlit as st
import streamlit.components.v1 as components

from frontend.utils.graphics import BREATH_CANVAS_HTML
from frontend.utils.api_client import (
    get_crisis_resources,
    send_chat_message,
    log_mood,
    get_mood_history,
)


def _time_greeting() -> str:
    hour = datetime.now().hour
    if hour < 12:
        return "Good morning"
    if hour < 17:
        return "Good afternoon"
    return "Good evening"


def render_home_page() -> None:
    """Page 1: Editorial Sanctuary Home, Arrival Hub, & Non-Medical Disclaimer."""
    c_left, c_right = st.columns([1.45, 1])
    with c_left:
        st.markdown(f"""
        <div class="sanctuary-hero" style="height:100%;">
            <span class="hero-eyebrow">A LITTLE SPACE JUST FOR YOU</span>
            <h1>{_time_greeting()}.<br>Take a gentle pause.</h1>
            <p>
                Some days call for a conversation. Others, a slow breath or a moment to check in.
                Start wherever you are.
            </p>
        </div>
        """, unsafe_allow_html=True)
    with c_right:
        st.html("""
        <div class="sanctuary-art" role="img" aria-label="A quiet sunrise over rolling green hills">
            <div class="art-orbit"></div>
            <div class="art-sun"></div>
            <div class="art-hill art-hill-back"></div>
            <div class="art-hill art-hill-front"></div>
            <div class="art-caption">A moment to exhale</div>
        </div>
        """)

    st.markdown("""
    <div class="notice-warm">
        <strong>⚠️ Non-Medical & Prototype Notice:</strong> MindCare AI is an educational technology <strong>prototype</strong>
        that requires clinical review before any real-world use. It is <strong>NOT</strong> a medical service, therapist,
        or psychiatric clinic. If you are in crisis, please open <strong>Crisis SOS</strong> or dial
        <strong>14416 (Tele-MANAS)</strong> / <strong>112</strong> immediately.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<h3 style='font-size:1.75rem; margin:8px 0 12px 0;'>Start with what you need</h3>", unsafe_allow_html=True)
    q1, q2, q3, q4 = st.columns(4)
    if q1.button("💬 Talk with Companion", type="primary", width="stretch"):
        st.session_state.active_page = "2. 💬 MindCare Chat"
        st.rerun()
    if q2.button("🌬️ Guided Breathwork", type="secondary", width="stretch"):
        st.session_state.active_page = "5. 🌬️ Wellness & Mindfulness"
        st.rerun()
    if q3.button("📊 Log Mood Check-in", type="secondary", width="stretch"):
        st.session_state.active_page = "4. 📊 Daily Mood Tracker"
        st.rerun()
    if q4.button("🚨 Urgent Crisis Help", type="secondary", width="stretch"):
        st.session_state.active_page = "3. 🚨 Crisis Support (SOS)"
        st.rerun()

    st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("""
        <div class="spa-card">
            <div style="font-size:1.85rem; margin-bottom:10px;">🌿</div>
            <h3 style="margin:0 0 8px 0; font-size:1.45rem;">Reflective Dialogue</h3>
            <p style="font-size:0.94rem; line-height:1.65; color:#52605B; margin:0;">
                CBT and DBT-inspired supportive listening with clear AI transparency — never claiming human identity.
            </p>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown("""
        <div class="spa-card">
            <div style="font-size:1.85rem; margin-bottom:10px;">🛡️</div>
            <h3 style="margin:0 0 8px 0; font-size:1.45rem;">Unbreakable Safety</h3>
            <p style="font-size:0.94rem; line-height:1.65; color:#52605B; margin:0;">
                Every message passes through multilingual safety rules (English, Hindi, Hinglish) before any LLM runs.
            </p>
        </div>
        """, unsafe_allow_html=True)
    with c3:
        st.markdown("""
        <div class="spa-card">
            <div style="font-size:1.85rem; margin-bottom:10px;">🔐</div>
            <h3 style="margin:0 0 8px 0; font-size:1.45rem;">Sovereign Memory</h3>
            <p style="font-size:0.94rem; line-height:1.65; color:#52605B; margin:0;">
                Nothing is persisted without your explicit opt-in consent. Inspect, edit, export, or wipe anytime.
            </p>
        </div>
        """, unsafe_allow_html=True)

    col_ex1, col_ex2 = st.columns([3.2, 1])
    with col_ex1:
        st.caption("Need privacy right away? Clear the active conversation from your screen in one click.")
    with col_ex2:
        if st.button("🚪 Quick Exit / Clear Chat", type="secondary", width="stretch"):
            st.session_state.messages = []
            st.session_state.quick_exited = True
            st.rerun()


def render_chat_page(username: str, session_uuid: str) -> None:
    """Page 2: Centered Pi.ai-style MindCare Companion Chat."""
    _, center_col, _ = st.columns([0.08, 1, 0.08])
    with center_col:
        st.markdown("""
        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin-bottom:16px;">
            <div>
                <h2 style="font-size:2.3rem; margin:0;">MindCare Companion</h2>
                <p style="color:#52605B; font-size:0.96rem; margin:2px 0 0 0;">
                    Pre-LLM Safety Screen Active • LangGraph Multi-Agent Orchestrator
                </p>
            </div>
            <span style="background:#E7F0EC; border:1px solid #9BC4B8; color:#1E3A34; padding:6px 14px; border-radius:999px; font-size:0.8rem; font-weight:700;">
                ● Quiet Space Open
            </span>
        </div>
        """, unsafe_allow_html=True)

        if "messages" not in st.session_state or not st.session_state.messages:
            st.session_state.messages = [
                {
                    "role": "assistant",
                    "content": (
                        "Hello. I am MindCare AI, an artificial intelligence wellness companion.\n\n"
                        "Take your time. You can share stress, anxiety, heavy thoughts, or ask for a calming exercise.\n\n"
                        "*How is your mind feeling right now?*"
                    ),
                    "timestamp": datetime.now().strftime("%I:%M %p"),
                    "is_crisis": False,
                    "emotion": None,
                    "confidence": None,
                    "exercises": [],
                }
            ]

        c1, c2, c3, c4 = st.columns(4)
        quick_choice = None
        if c1.button("🌧️ Feeling drained", type="secondary", width="stretch"):
            quick_choice = "I'm feeling deeply drained and exhausted lately."
        if c2.button("⚡ Racing anxiety", type="secondary", width="stretch"):
            quick_choice = "My heart is pounding and anxiety is racing."
        if c3.button("💔 Feeling alone", type="secondary", width="stretch"):
            quick_choice = "I feel very alone and isolated today."
        if c4.button("🌿 Grounding pause", type="secondary", width="stretch"):
            quick_choice = "Can you suggest a calming exercise to reset?"

        for msg in st.session_state.messages:
            with st.chat_message(msg["role"], avatar="🌿" if msg["role"] == "assistant" else "👤"):
                if msg.get("is_crisis"):
                    st.error("🚨 **CRISIS SAFETY WORKFLOW ACTIVATED** — Immediate Human Support Resources")
                st.markdown(msg["content"])

                if msg["role"] == "assistant":
                    badges_html = ""
                    if msg.get("emotion") and msg["emotion"] != "crisis_distress":
                        conf_txt = f" ({msg['confidence']:.0%})" if msg.get("confidence") else ""
                        badges_html += (
                            f'<span style="display:inline-block; background:#E7F0EC; color:#1E3A34; border:1px solid #9BC4B8; '
                            f'padding:2px 12px; border-radius:999px; font-size:0.78rem; font-weight:700; margin-right:6px;">'
                            f'Tone: {msg["emotion"]}{conf_txt}</span>'
                        )
                    for ex in msg.get("exercises", []):
                        badges_html += (
                            f'<span style="display:inline-block; background:#FDF0EB; color:#8C422B; border:1px solid #F3CFA8; '
                            f'padding:2px 12px; border-radius:999px; font-size:0.78rem; font-weight:700; margin-right:6px;">'
                            f'🧘 {ex}</span>'
                        )
                    if badges_html:
                        st.markdown(badges_html, unsafe_allow_html=True)

                if msg.get("timestamp"):
                    st.caption(msg["timestamp"])

        user_prompt = st.chat_input("Share freely — nothing is judged...") or quick_choice

        if user_prompt:
            ts = datetime.now().strftime("%I:%M %p")
            st.session_state.messages.append({"role": "user", "content": user_prompt, "timestamp": ts})
            with st.chat_message("user", avatar="👤"):
                st.markdown(user_prompt)
                st.caption(ts)

            with st.chat_message("assistant", avatar="🌿"):
                with st.spinner("Reflecting gently..."):
                    res = send_chat_message(session_uuid=session_uuid, message=user_prompt, username=username)

                is_crisis = bool(res.get("is_crisis"))
                if is_crisis:
                    st.error("🚨 **CRISIS SAFETY WORKFLOW ACTIVATED** — Normal chat bypassed for your safety.")

                st.markdown(res["reply"])
                reply_ts = datetime.now().strftime("%I:%M %p")
                emotion = res.get("detected_emotion")
                confidence = res.get("emotion_confidence")
                exercises = res.get("suggested_exercises", [])

                badges_html = ""
                if emotion and emotion != "crisis_distress":
                    conf_txt = f" ({confidence:.0%})" if confidence else ""
                    badges_html += (
                        f'<span style="display:inline-block; background:#E7F0EC; color:#1E3A34; border:1px solid #9BC4B8; '
                        f'padding:2px 12px; border-radius:999px; font-size:0.78rem; font-weight:700; margin-right:6px;">'
                        f'Tone: {emotion}{conf_txt}</span>'
                    )
                for ex in exercises:
                    badges_html += (
                        f'<span style="display:inline-block; background:#FDF0EB; color:#8C422B; border:1px solid #F3CFA8; '
                        f'padding:2px 12px; border-radius:999px; font-size:0.78rem; font-weight:700; margin-right:6px;">'
                        f'🧘 {ex}</span>'
                    )
                if badges_html:
                    st.markdown(badges_html, unsafe_allow_html=True)
                st.caption(reply_ts)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": res["reply"],
                    "timestamp": reply_ts,
                    "is_crisis": is_crisis,
                    "emotion": emotion,
                    "confidence": confidence,
                    "exercises": exercises,
                })


def render_crisis_sos_page() -> None:
    """Page 3: Crisis Support (SOS) with verified India helplines."""
    st.markdown("""
    <div style="background:linear-gradient(135deg, #881337 0%, #BE123C 100%); border-radius:28px; padding:36px 38px; color:#FFFFFF !important; margin-bottom:22px; box-shadow:0 20px 44px -12px rgba(190, 18, 60, 0.28);">
        <h1 style="color:#FFFFFF !important; font-size:2.6rem; margin:0 0 8px 0;">Immediate Crisis Support (India)</h1>
        <p style="color:#FFE4E6 !important; font-size:1.08rem; margin:0; line-height:1.6;">
            Free, confidential human support is available 24/7. You do not have to carry heavy pain alone.
        </p>
    </div>
    """, unsafe_allow_html=True)

    resources = get_crisis_resources()
    helplines = resources.get("mental_health_helplines", [])

    st.markdown("""
    <div class="crisis-card-spa">
        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:14px;">
            <div>
                <h3 style="color:#991B1B !important; font-size:1.45rem; margin:0 0 4px 0;">🚨 National Emergency Response System (India)</h3>
                <p style="color:#4B5563 !important; font-size:0.98rem; margin:0;">Police, ambulance, and urgent emergency response across India.</p>
            </div>
            <div>
                <span class="crisis-num-pill" style="font-size:1.45rem; padding:10px 26px;">DIAL 112</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    for idx, h in enumerate(helplines):
        target = c1 if idx % 2 == 0 else c2
        with target:
            alt = f" • Alt: <strong>{h.get('alternate_number')}</strong>" if h.get("alternate_number") else ""
            site = (
                f'<div style="margin-top:8px;"><a href="{h.get("website")}" target="_blank" '
                f'style="color:#B91C1C; font-weight:700; text-decoration:none;">Official Website →</a></div>'
                if h.get("website") else ""
            )
            st.markdown(f"""
            <div class="crisis-card-spa">
                <div style="display:flex; justify-content:space-between; align-items:flex-start; margin-bottom:8px;">
                    <h4 style="color:#991B1B !important; font-size:1.18rem; margin:0;">{h.get('name')}</h4>
                    <span class="crisis-num-pill">{h.get('number')}</span>
                </div>
                <p style="font-size:0.94rem; line-height:1.55; margin-bottom:8px; color:#374151 !important;">{h.get('description')}</p>
                <div style="font-size:0.86rem; color:#4B5563 !important;">
                    <strong>🕒 Availability:</strong> {h.get('availability', '24x7')}{alt}
                </div>
                {site}
            </div>
            """, unsafe_allow_html=True)

    st.warning(
        f"⚠️ **Verification Notice**: Last verified `{resources.get('last_verified', '2026-11-28')}`. "
        "Please re-verify helpline availability periodically before real-world use."
    )

    with st.expander("🌬️ 60-Second Grounding While You Dial"):
        st.markdown("""
        1. Place both feet flat on the floor and drop your shoulders.
        2. Inhale slowly through your nose for **4 seconds**.
        3. Hold gently for **4 seconds**.
        4. Exhale smoothly through your mouth for **6 seconds**.
        5. Call **14416** (Tele-MANAS) or **112** now.
        """)


def render_mood_tracker_page(username: str) -> None:
    """Page 4: Daily Mood Check-in & Timeline."""
    st.markdown("""
    <div style="margin-bottom:18px;">
        <h2 style="font-size:2.3rem; margin:0;">Daily Mood Journal</h2>
        <p style="color:#52605B; font-size:1rem; margin:4px 0 0 0;">
            Track your emotional weather with gentleness and curiosity.
        </p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2 = st.columns([1.15, 1])
    with c1:
        st.markdown('<div class="spa-card">', unsafe_allow_html=True)
        st.subheader("How are you arriving right now?")
        mood_choices = [
            "🌿 Calm", "☀️ Joy", "💖 Love", "🌧️ Sadness",
            "⚡ Anxiety", "🔥 Anger", "✨ Surprise", "🌫️ Exhausted"
        ]
        selected = st.radio("Select primary emotion:", mood_choices, horizontal=True)
        clean_mood = selected.split(" ", 1)[1]
        intensity = st.slider("Emotional Intensity (1 = Whisper, 10 = Intense wave)", 1, 10, 5)
        st.progress(intensity / 10.0, text=f"Intensity level: {intensity}/10")
        note = st.text_area("Private Reflection (Optional):", placeholder="What thoughts or physical sensations are present?")
        if st.button("✨ Save Mood Entry", type="primary", width="stretch"):
            res = log_mood(username=username, mood=clean_mood, intensity=intensity, note=note)
            if res and "_error" not in res:
                st.success(f"Recorded **{selected}** (Intensity {intensity}/10).")
            else:
                st.error(f"Could not save mood: {res.get('_error', 'Backend unavailable')}")
        st.markdown("</div>", unsafe_allow_html=True)

    with c2:
        st.markdown('<div class="spa-card">', unsafe_allow_html=True)
        st.subheader("Recent Check-in Timeline")
        history = get_mood_history(username)
        if not history:
            st.info("No mood entries logged yet. Your saved check-ins will appear here.")
        else:
            for item in history[:7]:
                ts = str(item.get("timestamp", ""))[:16].replace("T", " ")
                note_html = f"<div style='color:#52605B; font-style:italic; margin-top:4px;'>\"{item['note']}\"</div>" if item.get("note") else ""
                st.markdown(f"""
                <div style="background:#FAF7F2; border:1px solid #E5DDD2; border-left:4px solid #2D6A5E; border-radius:14px; padding:10px 14px; margin-bottom:10px;">
                    <div style="display:flex; justify-content:space-between; font-weight:700;">
                        <span>{item['mood']}</span>
                        <span style="color:#C96A4B;">{item['intensity']}/10</span>
                    </div>
                    <div style="font-size:0.78rem; color:#64748B;">{ts}</div>
                    {note_html}
                </div>
                """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)


def render_mindfulness_page() -> None:
    """Page 5: 60fps HTML5 Canvas Breath Studio + 5-4-3-2-1 + CBT Reframing."""
    st.markdown("""
    <div style="margin-bottom:18px;">
        <h2 style="font-size:2.3rem; margin:0;">Serenity Breath & Grounding Studio</h2>
        <p style="color:#52605B; font-size:1rem; margin:4px 0 0 0;">
            60fps interactive visual breathwork with optional gentle chimes, sensory grounding, and thought reframing.
        </p>
    </div>
    """, unsafe_allow_html=True)

    t1, t2, t3 = st.tabs(["🌬️ Canvas Breath Studio", "👁️ 5-4-3-2-1 Grounding", "💭 CBT Thought Reframing"])

    with t1:
        components.html(BREATH_CANVAS_HTML, height=490)

    with t2:
        st.markdown('<div class="spa-card">', unsafe_allow_html=True)
        st.subheader("Interactive 5-4-3-2-1 Sensory Anchors")
        c_5 = st.checkbox("👀 5 things I can SEE around me right now")
        c_4 = st.checkbox("🖐️ 4 things I can physically TOUCH (chair, sleeves, floor)")
        c_3 = st.checkbox("👂 3 sounds I can HEAR (ambient room, distant breeze, breath)")
        c_2 = st.checkbox("👃 2 scents I can SMELL (fresh air, coffee, soap)")
        c_1 = st.checkbox("💧 1 calming TASTE or grounding phrase (sip water)")
        done_count = sum([c_5, c_4, c_3, c_2, c_1])
        st.progress(done_count / 5.0, text=f"Grounding anchors completed: {done_count}/5")
        if done_count == 5:
            st.success("All 5 sensory anchors completed — welcome back to the present moment.")
        st.markdown("</div>", unsafe_allow_html=True)

    with t3:
        st.markdown('<div class="spa-card">', unsafe_allow_html=True)
        st.subheader("CBT Thought Reframing Card Builder")
        thought = st.text_input("1. Automatic stressful thought:", placeholder="e.g., 'I failed one test so my whole future is ruined.'")
        evidence = st.text_input("2. Facts that challenge this all-or-nothing thought:")
        reframe = st.text_input("3. Kinder, balanced alternative thought:")
        if thought and (evidence or reframe):
            st.markdown(f"""
            <div style="background:linear-gradient(135deg,#E7F0EC,#F6F1EA); border:1.5px solid #9BC4B8; border-radius:18px; padding:18px; margin-top:12px;">
                <div style="font-weight:800; color:#1E3A34; margin-bottom:6px;">🌿 Balanced Perspective Card</div>
                <p style="margin:4px 0;"><strong>Original thought:</strong> <em>"{thought}"</em></p>
                {f'<p style="margin:4px 0;"><strong>Reality check:</strong> {evidence}</p>' if evidence else ''}
                {f'<p style="margin:4px 0;"><strong>Balanced reframe:</strong> <strong>{reframe}</strong></p>' if reframe else ''}
            </div>
            """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

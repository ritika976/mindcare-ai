import json
from pathlib import Path
import streamlit as st
import plotly.graph_objects as go

from frontend.utils.graphics import SAFETY_PIPELINE_SVG
from frontend.utils.api_client import (
    get_mood_analytics,
    predict_emotion,
    get_memory_consent,
    set_memory_consent,
    list_memories,
    create_memory,
    update_memory,
    delete_memory,
    purge_memories,
    export_memories,
    list_contacts,
    add_contact,
    delete_contact,
    trigger_sos_check,
    get_system_status,
    update_llm_provider,
    get_ml_info,
)


def render_emotion_analytics_page(username: str) -> None:
    """Page 6: Emotion Analytics with Plotly Spline + Donut + Live ML Probe."""
    st.markdown("""
    <div style="margin-bottom:18px;">
        <h2 style="font-size:2.3rem; margin:0;">Emotion Analytics & ML Classifier</h2>
        <p style="color:#52605B; font-size:1rem; margin:4px 0 0 0;">
            Explore mood trajectories over time and test the trained Linear SVM Emotion Classifier.
        </p>
    </div>
    """, unsafe_allow_html=True)

    analytics = get_mood_analytics(username)
    c1, c2 = st.columns([1.3, 1])

    with c1:
        st.markdown('<div class="spa-card">', unsafe_allow_html=True)
        st.subheader("Mood Intensity Trajectory")
        trend = analytics.get("recent_trend", [])
        if trend:
            x_vals = [t["timestamp"][:16].replace("T", " ") for t in trend]
            y_vals = [t["intensity"] for t in trend]
            labels = [t["mood"] for t in trend]
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=x_vals,
                y=y_vals,
                text=labels,
                mode="lines+markers",
                line=dict(color="#286B5D", width=3.5, shape="spline"),
                marker=dict(size=10, color="#FFFFFF", line=dict(color="#4B907C", width=3)),
                fill="tozeroy",
                fillcolor="rgba(40, 107, 93, 0.12)",
            ))
            fig.update_layout(
                height=275,
                margin=dict(l=10, r=10, t=10, b=10),
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                yaxis=dict(range=[1, 10], gridcolor="rgba(229, 221, 210, 0.7)"),
                xaxis=dict(showgrid=False),
            )
            st.plotly_chart(fig, width="stretch")
        else:
            st.info("Log entries in **Mood Tracker** to populate your interactive spline trajectory.")

        m1, m2 = st.columns(2)
        m1.metric("Total Check-ins", analytics.get("total_entries", 0))
        m2.metric("Average Intensity", f"{analytics.get('average_intensity', 0.0)} / 10")
        st.markdown("</div>", unsafe_allow_html=True)

    with c2:
        st.markdown('<div class="spa-card">', unsafe_allow_html=True)
        st.subheader("Emotion Distribution")
        counts = analytics.get("mood_counts", {})
        if counts:
            fig_pie = go.Figure(data=[go.Pie(
                labels=list(counts.keys()),
                values=list(counts.values()),
                hole=0.54,
                marker=dict(colors=["#286B5D", "#4B907C", "#8BAF91", "#D99A70", "#A9C9B6", "#D8B68C"]),
            )])
            fig_pie.update_layout(
                height=310,
                margin=dict(l=10, r=10, t=10, b=10),
                paper_bgcolor="rgba(0,0,0,0)",
            )
            st.plotly_chart(fig_pie, width="stretch")
        else:
            st.info("Emotion distribution donut chart will appear after your first mood entry.")
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="spa-card">', unsafe_allow_html=True)
    st.subheader("Live ML Emotion Classifier Probe")
    st.caption("Served by `POST /api/v1/ml/predict-emotion` (Linear SVM trained on 19,948 deduplicated Hugging Face `dair-ai/emotion` samples, non-diagnostic).")
    sample_text = st.text_input("Enter a sentence to analyze emotional tone:", placeholder="e.g., I feel grateful and hopeful about tomorrow.")
    if st.button("Analyze Emotional Tone", type="primary") and sample_text:
        pred = predict_emotion(sample_text)
        if pred:
            st.success(f"Predicted Emotion: **{pred['predicted_emotion']}** (Confidence: `{pred['confidence']:.2%}`)")
            probs = pred.get("probabilities", {})
            if probs:
                sorted_items = sorted(probs.items(), key=lambda kv: kv[1], reverse=True)
                fig_bar = go.Figure(go.Bar(
                    x=[v for _, v in sorted_items],
                    y=[k for k, _ in sorted_items],
                    orientation="h",
                    marker=dict(color="#286B5D"),
                ))
                fig_bar.update_layout(
                    height=220,
                    margin=dict(l=10, r=10, t=10, b=10),
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    yaxis=dict(autorange="reversed"),
                    xaxis=dict(range=[0, 1]),
                )
                st.plotly_chart(fig_bar, width="stretch")
        else:
            st.error("ML prediction endpoint unavailable.")
    st.markdown("</div>", unsafe_allow_html=True)


def render_memory_vault_page(username: str) -> None:
    """Page 7: Memory & Privacy Vault (Consent, View, Add, Edit, Export, Delete)."""
    st.markdown("""
    <div style="margin-bottom:18px;">
        <h2 style="font-size:2.3rem; margin:0;">Memory & Privacy Vault</h2>
        <p style="color:#52605B; font-size:1rem; margin:4px 0 0 0;">
            100% opt-in memory backed by SQLite + ChromaDB. View, edit, export, or purge anytime.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="spa-card">', unsafe_allow_html=True)
    current_consent = get_memory_consent(username)
    new_consent = st.toggle("Enable Consensual Long-Term Memory Storage", value=current_consent)
    if new_consent != current_consent:
        set_memory_consent(username, new_consent)
        st.rerun()

    if current_consent:
        st.success("✅ **Consent Active**: MindCare AI may store coping preferences you explicitly save here.")
    else:
        st.info("🔒 **Zero-Retention Mode**: Memory storage is blocked until you explicitly toggle consent ON.")

    with st.form("add_memory_form"):
        c1, c2 = st.columns([3, 1])
        mem_text = c1.text_input("Add a wellness preference or coping note:", placeholder="e.g., Box breathing helps me calm down before meetings.")
        mem_cat = c2.selectbox("Category", ["preference", "coping_strategy", "value", "general"])
        if st.form_submit_button("Save Memory"):
            if not mem_text.strip():
                st.warning("Please enter memory text.")
            else:
                res = create_memory(username, mem_text.strip(), mem_cat)
                if res and res.get("stored"):
                    st.success("Memory saved securely.")
                    st.rerun()
                else:
                    st.error(res.get("_error", "Consent must be enabled before storing memories."))

    st.divider()
    st.subheader("Stored Memory Records")
    records = list_memories(username)
    if not records:
        st.write("No memory records stored.")
    else:
        for rec in records:
            with st.expander(f"[{rec['category']}] {rec['memory_text'][:65]}"):
                edited_text = st.text_input("Edit memory text", value=rec["memory_text"], key=f"edit_txt_{rec['id']}")
                col_a, col_b = st.columns(2)
                if col_a.button("Save Changes", type="primary", key=f"save_{rec['id']}"):
                    update_memory(rec["id"], edited_text, rec["category"])
                    st.success("Updated.")
                    st.rerun()
                if col_b.button("Delete Record", type="secondary", key=f"del_{rec['id']}"):
                    delete_memory(rec["id"])
                    st.rerun()

    st.divider()
    col_e1, col_e2 = st.columns(2)
    with col_e1:
        exported = export_memories(username)
        if exported:
            st.download_button(
                "📥 Export All Memories (JSON)",
                data=json.dumps(exported, indent=2),
                file_name=f"mindcare_memory_{username}.json",
                mime="application/json",
                width="stretch",
            )
    with col_e2:
        if st.button("🗑️ Purge All Stored Memories", type="secondary", width="stretch"):
            res = purge_memories(username)
            st.success(f"Purged {res.get('deleted_count', 0)} memory record(s).")
            st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)


def render_safety_ethics_page() -> None:
    """Page 8: Safety & Ethics Center (Visual Pipeline Diagram, ML Charts, Confusion Matrices)."""
    st.markdown("""
    <div style="margin-bottom:18px;">
        <h2 style="font-size:2.3rem; margin:0;">Safety & Ethics Center</h2>
        <p style="color:#52605B; font-size:1rem; margin:4px 0 0 0;">
            Architectural transparency into non-overridable safety guardrails and ML model evaluations.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="spa-card">', unsafe_allow_html=True)
    st.subheader("Safety-First Multi-Agent Routing Architecture")
    st.markdown(SAFETY_PIPELINE_SVG, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="spa-card">', unsafe_allow_html=True)
        st.subheader("Non-Negotiable Ethical Rules")
        st.markdown("""
        - **Deterministic Pre-LLM Safety Screen**: Runs English, Hindi, and Hinglish rules + ML distress check before any orchestrator call.
        - **Non-Overridable Routing**: Crisis triggers always divert away from normal chat.
        - **Zero Self-Harm Facilitation**: Never provides methods or dismisses suicidal statements.
        - **No Clinical Diagnosis**: Never assigns psychiatric labels or arbitrary scores.
        - **Transparent AI Nature**: Never claims to be human, have feelings, or encourage emotional dependence.
        - **Privacy-Preserving Logs**: Raw user reflections are excluded from logs and analytics.
        """)
        st.markdown("</div>", unsafe_allow_html=True)

    with c2:
        st.markdown('<div class="spa-card">', unsafe_allow_html=True)
        st.subheader("ML Model Comparison (dair-ai/emotion)")
        fig_comp = go.Figure(data=[
            go.Bar(name="Accuracy", x=["Naive Bayes", "Logistic Regression", "Linear SVM"], y=[0.6837, 0.8501, 0.8880], marker_color="#8BAF91"),
            go.Bar(name="Weighted F1", x=["Naive Bayes", "Logistic Regression", "Linear SVM"], y=[0.6281, 0.8451, 0.8872], marker_color="#286B5D"),
        ])
        fig_comp.update_layout(
            barmode="group",
            height=265,
            margin=dict(l=10, r=10, t=10, b=10),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            yaxis=dict(range=[0, 1]),
        )
        st.plotly_chart(fig_comp, width="stretch")
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="spa-card">', unsafe_allow_html=True)
    st.subheader("Confusion Matrix Visualizations & Safety Report")
    img_dir = Path("docs/images")
    if img_dir.exists():
        imgs = sorted(img_dir.glob("confusion_matrix_*.png"))
        if imgs:
            cols = st.columns(len(imgs))
            for col, img_path in zip(cols, imgs):
                col.image(str(img_path), caption=img_path.stem.replace("_", " ").title(), width="stretch")
    safety_doc = Path("docs/SAFETY_REPORT.md")
    if safety_doc.exists():
        with st.expander("View Full Crisis Benchmark Report (`docs/SAFETY_REPORT.md`)"):
            st.markdown(safety_doc.read_text(encoding="utf-8"))
    st.markdown("</div>", unsafe_allow_html=True)


def render_emergency_contacts_page(username: str) -> None:
    """Page 9: User-Managed Emergency Contacts."""
    st.markdown("""
    <div style="margin-bottom:18px;">
        <h2 style="font-size:2.3rem; margin:0;">Trusted Emergency Contacts</h2>
        <p style="color:#52605B; font-size:1rem; margin:4px 0 0 0;">
            Keep trusted friends or family numbers ready during difficult moments.
        </p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2 = st.columns([1, 1.2])
    with c1:
        st.markdown('<div class="spa-card">', unsafe_allow_html=True)
        st.subheader("Add Trusted Contact")
        with st.form("add_contact_form"):
            name = st.text_input("Contact Name")
            rel = st.selectbox("Relationship", ["Friend", "Parent", "Sibling", "Spouse / Partner", "Counselor", "Other"])
            phone = st.text_input("Phone Number", placeholder="+91 98XXXXXXXX")
            sos_flag = st.checkbox("Mark as primary SOS contact")
            if st.form_submit_button("Save Contact", width="stretch"):
                if not name.strip() or not phone.strip():
                    st.warning("Name and phone number are required.")
                else:
                    res = add_contact(username, name.strip(), rel, phone.strip(), sos_flag)
                    if res and "_error" not in res:
                        st.success(f"Added **{name}**.")
                        st.rerun()
                    else:
                        st.error("Failed to save contact.")
        st.markdown("</div>", unsafe_allow_html=True)

    with c2:
        st.markdown('<div class="spa-card">', unsafe_allow_html=True)
        st.subheader("Saved Trusted Contacts")
        contacts = list_contacts(username)
        if not contacts:
            st.info("No trusted contacts saved yet.")
        else:
            for c in contacts:
                col_i, col_d = st.columns([4, 1])
                badge = " • 🌟 Primary SOS" if c.get("is_notified_on_sos") else ""
                col_i.markdown(f"**{c['name']}** ({c['relationship_label']}){badge}  \n📞 `{c['phone_number']}`")
                if col_d.button("Remove", type="secondary", key=f"rm_c_{c['id']}"):
                    delete_contact(c["id"])
                    st.rerun()
                st.divider()

        if st.button("Check SOS Alert Status", type="primary", width="stretch"):
            sos_res = trigger_sos_check(username)
            if sos_res:
                st.warning(sos_res.get("message", "Prototype mode: no automatic SMS sent."))
        st.markdown("</div>", unsafe_allow_html=True)


def render_settings_status_page(username: str) -> None:
    """Page 10: Settings & System Status."""
    st.markdown("""
    <div style="margin-bottom:18px;">
        <h2 style="font-size:2.3rem; margin:0;">Settings & System Status</h2>
        <p style="color:#52605B; font-size:1rem; margin:4px 0 0 0;">
            Configure LLM provider, inspect ML model health, and check API diagnostics.
        </p>
    </div>
    """, unsafe_allow_html=True)

    status = get_system_status()
    if status:
        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Backend API", "Online ✅")
        k2.metric("LLM Provider", status.get("llm_provider", "mock").upper())
        k3.metric("ML Classifier", status.get("ml_model_name", "N/A"))
        k4.metric("Database", "SQLite Ready")

    st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="spa-card">', unsafe_allow_html=True)
        st.subheader("Subsystem Telemetry")
        if status:
            st.json(status)
        else:
            st.error("❌ Backend Offline — start FastAPI on port 8000.")
        st.markdown("</div>", unsafe_allow_html=True)

    with c2:
        st.markdown('<div class="spa-card">', unsafe_allow_html=True)
        st.subheader("LLM Provider Selection")
        current_provider = (status or {}).get("llm_provider", "mock")
        options = ["mock", "gemini", "openai"]
        idx = options.index(current_provider) if current_provider in options else 0
        selected_provider = st.selectbox("Active LLM Provider", options, index=idx)
        model_override = st.text_input(
            "Model Name (optional)",
            value=(status or {}).get("llm_model", "mock-empathy-v1"),
        )
        if st.button("Apply Provider Settings", type="primary", width="stretch"):
            res = update_llm_provider(selected_provider, model_override)
            if res and res.get("updated"):
                st.success(f"Provider updated to **{selected_provider}** (`{res.get('llm_model')}`).")
            else:
                st.error("Failed to update provider settings.")
        st.caption("`gemini` and `openai` require API keys in `.env`; on failure, MindCare AI safely falls back to the offline mock provider.")
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="spa-card">', unsafe_allow_html=True)
    st.subheader("Active ML Emotion Classifier Metadata")
    ml_info = get_ml_info()
    if ml_info:
        st.json(ml_info)
    else:
        st.warning("ML model metadata unavailable.")
    st.markdown("</div>", unsafe_allow_html=True)

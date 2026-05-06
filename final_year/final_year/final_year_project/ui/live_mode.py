import streamlit as st
import time
from core.live_camera import get_live_frames
from pipeline.live_pipeline import run_live_inference

def render_live():
    st.markdown("## 📹 Live Surveillance Dashboard")

    # ---------------- Sidebar ----------------
    sidebar = st.sidebar
    sidebar.header("⚙ Controls")

    if "live_running" not in st.session_state:
        st.session_state.live_running = False

    if sidebar.button("▶ Start Live Monitoring"):
        st.session_state.live_running = True

    if sidebar.button("⛔ Stop"):
        st.session_state.live_running = False
        st.session_state.page = "home"
        st.rerun()

    if sidebar.button("🏠 Back to Home"):
        st.session_state.live_running = False
        st.session_state.page = "home"
        st.rerun()

    status_box = sidebar.empty()

    # ---------------- Layout ----------------
    col_main, col_side = st.columns([2, 1], gap="large")

    with col_main:
        collage_placeholder = st.empty()

    with col_side:
        alert_placeholder = st.empty()
        reason_placeholder = st.empty()

    visuals_placeholder = st.empty()

    cycle = 0

    # ---------------- Live Loop ----------------
    while st.session_state.live_running:
        cycle += 1
        status_box.info(f"🔄 Live cycle {cycle}")

        frames = get_live_frames(max_frames=18)

        with st.spinner("🧠 LLM analyzing live activity..."):
            result, collage, selected, heatmaps = run_live_inference(
                frames,
                return_visuals=True
            )

        # ---- Immediate Output ----
        collage_placeholder.image(
            collage,
            caption=f"Selected Motion Frames (Cycle {cycle})",
            use_container_width=True
        )

        if "Anomaly: Yes" in result:
            alert_placeholder.error("🚨 ANOMALY DETECTED")
        else:
            alert_placeholder.success("✅ Normal Activity")

        reason_placeholder.info(result)

        # ---- Visual Reasoning (Below Output) ----
        with visuals_placeholder.container():
            with st.expander(
                "📊 Visual Reasoning – Motion & Selected Frames",
                expanded=False
            ):
                st.markdown(
                    "<p style='color:#80deea;'>Scroll to inspect live motion patterns</p>",
                    unsafe_allow_html=True
                )

                for i in range(len(heatmaps)):
                    col1, col2 = st.columns(2)

                    with col1:
                        st.image(
                            selected[i],
                            caption=f"Frame {i+1}",
                            use_container_width=True
                        )

                    with col2:
                        st.image(
                            heatmaps[i],
                            caption="Motion Heatmap",
                            use_container_width=True
                        )

        time.sleep(0.5)

    status_box.warning("⏹ Live monitoring stopped")

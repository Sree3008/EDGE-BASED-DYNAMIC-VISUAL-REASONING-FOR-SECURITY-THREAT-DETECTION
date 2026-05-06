import streamlit as st
import tempfile
from core.video_reader import extract_frames
from pipeline.video_pipeline import run_video_inference

def render_video():
    st.markdown("## 🎞 Video Anomaly Analysis")

    uploaded = st.file_uploader(
        "Upload CCTV / Surveillance Video",
        type=["mp4", "avi", "mov"]
    )

    if uploaded:
        with st.spinner("🔍 Analyzing video using multimodal AI..."):
            with tempfile.NamedTemporaryFile(delete=False) as tmp:
                tmp.write(uploaded.read())
                frames = extract_frames(tmp.name)

            result, selected_frames, heatmaps = run_video_inference(
                frames,
                return_visuals=True
            )

        # ---------------- Result ----------------
        st.divider()

        if "Anomaly: Yes" in result:
            st.error("🚨 Anomaly Detected")
        else:
            st.success("✅ Normal Activity")

        st.subheader("🧠 AI Reasoning")
        st.info(result)

        # ---------------- Visual Reasoning ----------------
        with st.expander("📊 Visual Reasoning (Motion-Based Frames)", expanded=False):
            st.markdown(
                "<p style='color:#80deea;'>Scroll to inspect motion patterns</p>",
                unsafe_allow_html=True
            )

            for i in range(min(len(heatmaps), 24)):
                col1, col2 = st.columns(2)

                with col1:
                    st.image(
                        selected_frames[i],
                        caption=f"Frame {i+1}",
                        use_container_width=True
                    )

                with col2:
                    st.image(
                        heatmaps[i],
                        caption="Motion Heatmap",
                        use_container_width=True
                    )

    st.sidebar.button(
        "⬅ Back to Home",
        on_click=lambda: st.session_state.update({"page": "home"})
    )

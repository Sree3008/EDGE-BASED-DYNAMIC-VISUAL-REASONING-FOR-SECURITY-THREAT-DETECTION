import streamlit as st

def render_home():
    st.markdown(
        """
        <h1 style='text-align:center; color:#00e5ff; text-shadow: 0 0 20px rgba(0, 229, 255, 0.5);'>
        🚨 AI Crime Anomaly Detection
        </h1>
        <p style='text-align:center; color:#b388ff; font-size:20px; font-weight:500;'>
        Real-time anomaly detection using multimodal LLMs
        </p>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.subheader("📹 Live Surveillance Mode")
        st.write(
            """
            - Real-time camera monitoring  
            - Continuous anomaly detection with sync
            - Temporal reasoning parallel work
            """
        )
        if st.button("▶ Start Live Mode", use_container_width=True):
            st.session_state.page = "live"
            st.rerun()

    with col2:
        st.subheader("🎞 Video Analysis Mode")
        st.write(
            """
            - Upload CCTV footage  
            - Temporal reasoning  
            - AI-generated explanation  
            """
        )
        if st.button("📂 Analyze Video", use_container_width=True):
            st.session_state.page = "video"
            st.rerun()

    st.divider()


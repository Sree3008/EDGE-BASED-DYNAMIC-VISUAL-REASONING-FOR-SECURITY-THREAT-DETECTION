import streamlit as st
from ui.home import render_home
from ui.live_mode import render_live
from ui.video_mode import render_video

st.set_page_config(
    page_title="AI Crime Anomaly Detection",
    page_icon="🚨",
    layout="wide"
)

# Vibrant Colorful Theme
st.markdown(
    """
    <style>
    /* Main background - deeper gradient with purple & teal */
    .stApp {
        background: linear-gradient(135deg, #1a237e 0%, #283593 25%, #0d47a1 50%, #006064 75%, #004d40 100%);
        min-height: 100vh;
    }
    
    /* Sidebar - rich purple to teal gradient */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #311b92 0%, #4527a0 30%, #1565c0 70%, #00838f 100%);
    }
    
    [data-testid="stSidebar"] * {
        color: #e0f7fa !important;
    }
    
    /* Headers - bright cyan/turquoise */
    h1, h2, h3, .stMarkdown h1, .stMarkdown h2, .stMarkdown h3 {
        color: #00e5ff !important;
        text-shadow: 0 0 10px rgba(0, 229, 255, 0.3);
    }
    
    /* Subheaders - light purple/lavender */
    .stSubheader, h4, h5 {
        color: #b388ff !important;
    }
    
    /* Regular text - light blue */
    p, span, label, .stMarkdown {
        color: #b3e5fc !important;
    }
    
    /* Primary Buttons - vibrant gradient */
    .stButton > button {
        background: linear-gradient(135deg, #7c4dff 0%, #536dfe 50%, #00b8d4 100%);
        color: white !important;
        border: none;
        border-radius: 12px;
        font-weight: 700;
        padding: 12px 24px;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(124, 77, 255, 0.4);
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #651fff 0%, #304ffe 50%, #00acc1 100%);
        box-shadow: 0 6px 25px rgba(124, 77, 255, 0.6);
        transform: translateY(-2px);
    }
    
    /* Cards/Containers - semi-transparent dark */
    [data-testid="stVerticalBlock"] > div {
        background: rgba(30, 30, 60, 0.5);
        border-radius: 15px;
        padding: 10px;
        border: 1px solid rgba(124, 77, 255, 0.2);
    }
    
    /* Expander - deep purple */
    .streamlit-expanderHeader {
        background: linear-gradient(90deg, #4527a0, #1565c0) !important;
        color: #e0f7fa !important;
        border-radius: 10px;
        font-weight: 600;
    }
    
    /* Info boxes - teal accent */
    .stAlert {
        background: rgba(0, 77, 64, 0.6) !important;
        border-left: 4px solid #00e5ff !important;
        color: #e0f7fa !important;
        border-radius: 8px;
    }
    
    /* Success message - green accent */
    div[data-testid="stAlert"]:has(.st-emotion-cache-1wbqy5l) {
        background: rgba(27, 94, 32, 0.6) !important;
        border-left: 4px solid #69f0ae !important;
    }
    
    /* Error message - coral/red accent */
    div[data-testid="stAlert"]:has(.st-emotion-cache-18ni7ap) {
        background: rgba(183, 28, 28, 0.6) !important;
        border-left: 4px solid #ff5252 !important;
    }
    
    /* File uploader - dark with purple border */
    [data-testid="stFileUploader"] {
        background: rgba(49, 27, 146, 0.4);
        border: 2px dashed #7c4dff;
        border-radius: 15px;
        padding: 15px;
    }
    
    [data-testid="stFileUploader"] label {
        color: #b388ff !important;
    }
    
    /* Divider - gradient line */
    hr {
        border: none;
        height: 2px;
        background: linear-gradient(90deg, #7c4dff, #00e5ff, #69f0ae);
    }
    
    /* Spinner - cyan */
    .stSpinner > div {
        border-top-color: #00e5ff !important;
    }
    
    /* Columns styling */
    [data-testid="column"] {
        background: rgba(40, 53, 147, 0.3);
        border-radius: 15px;
        padding: 20px;
        border: 1px solid rgba(0, 229, 255, 0.2);
    }
    
    /* Images */
    [data-testid="stImage"] {
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
    }
    
    /* Metrics/Stats */
    [data-testid="stMetric"] {
        background: linear-gradient(135deg, rgba(124, 77, 255, 0.3), rgba(0, 184, 212, 0.3));
        padding: 15px;
        border-radius: 12px;
    }
    
    /* Scrollbar styling */
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: #1a237e;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, #7c4dff, #00b8d4);
        border-radius: 4px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

page = st.session_state.get("page", "home")

if page == "home":
    render_home()
elif page == "live":
    render_live()
elif page == "video":
    render_video()

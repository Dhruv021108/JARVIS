import streamlit as st
import pandas as pd
import plotly.express as px
from google import genai
import io

# ==========================================
# 1. APP CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="Jarvis: Data Intelligence", 
    layout="wide", 
    page_icon="🛡️"
)

# --- YOUR GOOGLE API KEY ---
# Get this from: https://aistudio.google.com/
API_KEY = "AIzaSyByGlYDxwaWHdGlI3-BnwWmQ9K_SzafOc8" 

# ==========================================
# 2. JARVIS NEURAL CORE (AI SETUP)
# ==========================================
@st.cache_resource
def get_jarvis_client():
    if not API_KEY or "PASTE" in API_KEY:
        st.error("⚠️ Jarvis Offline: Please enter your API Key in the code.")
        return None
    try:
        # Initializing the 2026 Google GenAI Client
        return genai.Client(api_key=API_KEY)
    except Exception as e:
        st.error(f"❌ Connection Failure: {e}")
        return None

client = get_jarvis_client()

# ==========================================
# 3. SIDEBAR: DATA SOURCE
# ==========================================
with st.sidebar:
    st.title("📂 Jarvis Systems")
    st.markdown("---")
    file = st.file_uploader("Upload Analyst Data (CSV/XLSX)", type=["csv", "xlsx"])
    
    if st.button("Reset Neural Memory"):
        st.session_state.messages = []
        st.rerun()
    
    st.info("2026 Edition | Model: Gemini 2.5 Flash")

# ==========================================
# 4. MAIN INTERFACE
# ==========================================
st.title("🛡️ Jarvis: Data Intelligence Assistant")

if not file:
    st.info("👋 Welcome. I am Jarvis. Please upload a dataset in the sidebar to begin analysis.")
    # Professional Data Analyst Diagram placeholder
    # 
else:
    # --- Data Ingestion ---
    try:
        if file.name.endswith('.csv'):
            df = pd.read_csv(file)
        else:
            df = pd.read_excel(file)
        
        st.success(f"Successfully ingested {len(df)} rows of data.")

        # --- Dashboard Layout ---
        left_panel, right_panel = st.columns([1, 1])

        with left_panel:
            st.subheader("📊 Data Explorer")
            st.dataframe(df.head(20), use_container_width=True)
            
            with st.expander("📈 Statistical Intelligence"):
                st.write(df.describe())
                st.write("Columns:", df.columns.tolist())

        with right_panel:
            st.subheader("🧠 Neural Analysis")
            
            # Chat History Memory
            if "messages" not in st.session_state:
                st.session_state.messages = []

            for msg in st.session_state.messages:
                with st.chat_message(msg["role"]):
                    st.markdown(msg["content"])

            # --- Chat Input & AI Logic ---
            if prompt := st.chat_input("Ask Jarvis (e.g., 'Identify outliers' or 'Show correlations')"):
                st.session_state.messages.append({"role": "user", "content": prompt})
                with st.chat_message("user"):
                    st.markdown(prompt)

                with st.chat_message("assistant"):
                    with st.spinner("Processing Neural Pathways..."):
                        if client:
                            try:
                                # We provide Jarvis with the column context so it understands YOUR data
                                context = (
                                    f"You are Jarvis, a senior data analyst. "
                                    f"The current dataset has columns: {df.columns.tolist()}. "
                                    f"Answer the following based on this data: "
                                )
                                
                                # Using the 2026 stable Gemini 2.5 Flash model
                                response = client.models.generate_content(
                                    model="gemini-2.5-flash",
                                    contents=context + prompt
                                )
                                
                                result = response.text
                                st.markdown(result)
                                st.session_state.messages.append({"role": "assistant", "content": result})
                            
                            except Exception as e:
                                st.error(f"Jarvis Logic Error: {e}")
                        else:
                            st.warning("Client connection lost. Check API Key.")

    except Exception as e:
        st.error(f"Critical System Fault: {e}")

# ==========================================
# 5. FOOTER
# ==========================================
st.markdown("---")
st.caption("Jarvis Engine v4.1.0 | Status: Optimal | Python 3.14 detected")
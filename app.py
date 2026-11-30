import streamlit as st
import pandas as pd
import os
from database_manager import DatabaseManager

st.set_page_config(page_title="Library Dashboard", page_icon="📚")
st.title("📚 City Library Dashboard")

# Instantiate the Database Manager
db = DatabaseManager()

tab1, tab2, tab3 = st.tabs(["📖 AI Book Analysis", "✍️ Author Scorecard", "📁 Upload Files"])

with tab1:
    try:
        conn = db.get_connection()
        df_ai = pd.read_sql("SELECT * FROM real_ai_analysis", conn)
        conn.close()
        
        st.sidebar.header("Filters")
        show_high_confidence = st.sidebar.checkbox("Show only High Confidence (>80%)")
        
        if show_high_confidence:
            display_df = df_ai[df_ai["ai_confidence"] > 0.80]
            st.warning(f"Filtering to {len(display_df)} high-confidence results.")
        else:
            display_df = df_ai
            st.info("Showing all AI analyzed books.")
            
        st.dataframe(display_df, width="stretch", hide_index=True)
    except Exception:
        st.error("No data found. Please run run_pipeline_oop.py first.")

with tab2:
    st.subheader("Author Performance")
    try:
        df_scorecard = db.get_author_scorecard()
        st.dataframe(df_scorecard, width="stretch", hide_index=True)
    except Exception:
        st.error("Could not load scorecard. Make sure you ran the pipeline.")

with tab3:
    st.subheader("Upload Publisher Catalogs")
    uploaded_file = st.file_uploader("Choose a file", type=["pdf", "xlsx", "csv"])
    
    if uploaded_file is not None:
        save_path = os.path.join("uploads", uploaded_file.name)
        os.makedirs("uploads", exist_ok=True)
        
        with open(save_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
            
        conn = db.get_connection()
        cursor = conn.cursor()
        
        # Create the table if it doesn't exist yet
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS file_uploads (
                upload_id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT NOT NULL,
                file_path TEXT NOT NULL,
                upload_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        cursor.execute(
            "INSERT INTO file_uploads (filename, file_path) VALUES (?, ?)",
            (uploaded_file.name, save_path)
        )
        conn.commit()
        conn.close()
        
        st.success(f"File '{uploaded_file.name}' uploaded and logged!")
        
    st.divider()
    st.write("### Upload History")
    try:
        conn = db.get_connection()
        df_uploads = pd.read_sql("SELECT * FROM file_uploads ORDER BY upload_time DESC", conn)
        conn.close()
        st.dataframe(df_uploads, width="stretch", hide_index=True)
    except Exception:
        st.info("No files uploaded yet.")
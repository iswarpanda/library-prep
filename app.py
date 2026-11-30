import streamlit as st
import pandas as pd
import sqlite3
import os
import shutil # Used for saving files

st.set_page_config(page_title="Library Dashboard", page_icon="📚")
st.title("📚 City Library Dashboard")

# Create three tabs in the UI
tab1, tab2, tab3 = st.tabs(["📖 AI Book Analysis", "✍️ Author Scorecard", "📁 Upload Files"])

conn = sqlite3.connect("library.db")

# --- TAB 1: AI Book Analysis ---
with tab1:
    try:
        df_ai = pd.read_sql("SELECT * FROM real_ai_analysis", conn)
        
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
        st.error("No data found. Please run real_ai_pipeline.py first.")

# --- TAB 2: Author Scorecard ---
with tab2:
    st.subheader("Author Performance")
    st.write("This uses SQL GROUP BY to calculate stats per author.")
    
    query = """
        SELECT 
            b.author, 
            COUNT(a.book_id) as total_books,
            ROUND(AVG(a.ai_confidence), 2) as avg_confidence
        FROM real_ai_analysis a
        JOIN books b ON a.book_id = b.book_id
        GROUP BY b.author
        ORDER BY total_books DESC
    """
    try:
        df_scorecard = pd.read_sql(query, conn)
        st.dataframe(df_scorecard, width="stretch", hide_index=True)
    except Exception:
        st.error("Could not load scorecard. Make sure you ran db_relational.py and the AI pipeline.")

# --- TAB 3: File Upload & Logging ---
with tab3:
    st.subheader("Upload Publisher Catalogs")
    st.write("Upload a PDF or Excel file. The system will save the file and log it in the database.")
    
    uploaded_file = st.file_uploader("Choose a file", type=["pdf", "xlsx", "csv"])
    
    if uploaded_file is not None:
        # 1. Define the save path
        save_path = os.path.join("uploads", uploaded_file.name)
        
        # 2. Save the file to the local 'uploads' folder
        with open(save_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
            
        # 3. Log it in the SQL Database
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO file_uploads (filename, file_path) VALUES (?, ?)",
            (uploaded_file.name, save_path)
        )
        conn.commit()
        
        st.success(f"File '{uploaded_file.name}' successfully uploaded and saved to '{save_path}'!")
        
    st.divider()
    st.write("### Upload History (from SQL Database)")
    
    try:
        df_uploads = pd.read_sql("SELECT * FROM file_uploads ORDER BY upload_time DESC", conn)
        st.dataframe(df_uploads, width="stretch", hide_index=True)
    except Exception:
        st.info("No files uploaded yet.")

conn.close()
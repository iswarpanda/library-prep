import streamlit as st
import pandas as pd
import os
from database_manager import DatabaseManager

st.set_page_config(page_title="Library Dashboard", page_icon="📚")
st.title("📚 City Library Dashboard")

db = DatabaseManager()
db.create_users_table() # Ensure the users table exists

# --- SESSION STATE LOGIC ---
# If 'logged_in' is not in the session, default it to False
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# --- LOGIN SCREEN ---
if not st.session_state.logged_in:
    st.subheader("🔒 Librarian Login")
    st.write("Please log in to access the dashboard.")
    
    # Use st.form so the page doesn't reload on every keystroke
    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submit = st.form_submit_button("Login")
        
        if submit:
            if db.verify_login(username, password):
                st.session_state.logged_in = True
                st.session_state.username = username
                st.rerun() # Rerun the app to show the dashboard
            else:
                st.error("Invalid username or password. (Try admin / library123)")
                
    st.stop() # Stops the rest of the page from loading if not logged in

# --- DASHBOARD (Only shows if logged in) ---
st.sidebar.success(f"Logged in as: {st.session_state.username}")
if st.sidebar.button("Logout"):
    st.session_state.logged_in = False
    st.rerun()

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
    st.write(f"Uploading as user: **{st.session_state.username}**")
    
    uploaded_file = st.file_uploader("Choose a file", type=["pdf", "xlsx", "csv"])
    
    if uploaded_file is not None:
        save_path = os.path.join("uploads", uploaded_file.name)
        os.makedirs("uploads", exist_ok=True)
        
        with open(save_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
            
        conn = db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS file_uploads (
                upload_id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT NOT NULL,
                file_path TEXT NOT NULL,
                uploaded_by TEXT,
                upload_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        cursor.execute(
            "INSERT INTO file_uploads (filename, file_path, uploaded_by) VALUES (?, ?, ?)",
            (uploaded_file.name, save_path, st.session_state.username)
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
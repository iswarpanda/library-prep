import streamlit as st
import pandas as pd
import sqlite3

st.set_page_config(page_title="Library AI Dashboard", page_icon="📚")
st.title("📚 City Library AI Dashboard")
st.write("This data was processed by the AI Engine.")

# Connect to DB
conn = sqlite3.connect("library.db")

try:
    # Read the new AI table we just created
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

except Exception as e:
    st.error("No data found. Please run real_ai_pipeline.py first.")

conn.close()
import streamlit as st
import pandas as pd

# Set the page title and layout
st.set_page_config(page_title="Library Dashboard", page_icon="📚")
st.title("📚 City Library Dashboard")
st.write("Welcome to the library administration portal.")

# Load and merge data (just like we did in the script)
df_books = pd.read_csv("books.csv")
df_loans = pd.read_csv("loans.csv")
df_merged = pd.merge(df_loans, df_books, on="book_id", how="inner")

# Create an interactive checkbox in the sidebar
st.sidebar.header("Filters")
show_overdue = st.sidebar.checkbox("Show only overdue books (>14 days)")

# Apply the filter based on the checkbox
if show_overdue:
    display_df = df_merged[df_merged["days_late"] > 14]
    st.warning(f"Showing {len(display_df)} overdue books!")
else:
    display_df = df_merged
    st.info("Showing all current loans.")

# Display the data as an interactive, sortable table in the browser
st.dataframe(
    display_df[["loan_id", "member_name", "title", "days_late"]],
    width='stretch',
    hide_index=True
)
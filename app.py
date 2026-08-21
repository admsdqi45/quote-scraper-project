import streamlit as st
import pandas as pd

# Page Title
st.title("🌟 Quotes Explorer Dashboard")
st.write("Explore and search through your scraped quote dataset interactively!")

# Load dataset
@st.cache_data
def load_data():
    return pd.read_csv('quotes.csv')

df = load_data()

# Show total stats
st.metric(label="Total Quotes Loaded", value=len(df))

# Interactive Search Box
search_term = st.text_input("Search quotes by keyword:", "")

if search_term:
    filtered_df = df[df['Quote'].str.lower().str.contains(search_term.lower(), na=False)]
    st.write(f"Found **{len(filtered_df)}** results for **'{search_term}'**:")
    st.dataframe(filtered_df[['Quote', 'Author', 'Tags']])
else:
    st.write("Here is a preview of your full dataset:")
    st.dataframe(df)
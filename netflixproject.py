import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------------------------------
#                APP TITLE
# -------------------------------------------------------
st.title("📊 Netflix Data Analysis Dashboard")

# -------------------------------------------------------
#                LOAD DATA
# -------------------------------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("netflix.csv")
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    return df

df = load_data()

st.subheader("🔍 Dataset Preview")
st.write(df.head())

# -------------------------------------------------------
#       BASIC INFORMATION ABOUT DATASET
# -------------------------------------------------------
st.subheader("📌 Dataset Information")
st.write("Number of Rows:", df.shape[0])
st.write("Number of Columns:", df.shape[1])
st.write(df.describe())

# -------------------------------------------------------
#       RELEASE YEAR ANALYSIS
# -------------------------------------------------------
st.subheader("📅 Release Year Distribution")

fig, ax = plt.subplots(figsize=(10,4))
df['release_year'].value_counts().sort_index().plot(kind='bar', ax=ax)
ax.set_title("Content Released Over Years")
ax.set_xlabel("Release Year")
ax.set_ylabel("Count")
st.pyplot(fig)

# -------------------------------------------------------
#       CONTENT TYPE ANALYSIS (Movies / TV Shows)
# -------------------------------------------------------
st.subheader("🎬 Content Type Distribution")

fig2, ax2 = plt.subplots()
df['type'].value_counts().plot(kind='pie', autopct='%1.1f%%', ax=ax2)
ax2.set_ylabel("")
st.pyplot(fig2)

# -------------------------------------------------------
#       GENRE/ CATEGORY ANALYSIS
# -------------------------------------------------------
st.subheader("📚 Most Common Genres")

fig3, ax3 = plt.subplots(figsize=(8,4))
df['listed_in'].str.split(', ', expand=True).stack().value_counts().head(10).plot(kind='bar', ax=ax3)
ax3.set_title("Top 10 Genres")
ax3.set_xlabel("Genres")
ax3.set_ylabel("Count")
st.pyplot(fig3)

# -------------------------------------------------------
#       COUNTRY ANALYSIS
# -------------------------------------------------------
st.subheader("🌍 Top Producing Countries")

fig4, ax4 = plt.subplots(figsize=(8,4))
df['country'].dropna().str.split(', ', expand=True).stack().value_counts().head(10).plot(kind='bar', ax=ax4)
ax4.set_title("Top 10 Countries Producing Content")
ax4.set_xlabel("Country")
ax4.set_ylabel("Count")
st.pyplot(fig4)

# -------------------------------------------------------
#       SEARCH BY TITLE
# -------------------------------------------------------
st.subheader("🔎 Search Netflix Titles")

title_search = st.text_input("Enter movie/show name")

if title_search:
    results = df[df['title'].str.contains(title_search, case=False, na=False)]
    st.write(results if not results.empty else "No matching title found.")

# -------------------------------------------------------
#       FILTER BY TYPE
# -------------------------------------------------------
st.subheader("🎛 Filter Content Type")

content_type = st.selectbox("Select Type", ["All", "Movie", "TV Show"])

if content_type != "All":
    st.write(df[df['type'] == content_type.lower()])
else:
    st.write(df)

# -------------------------------------------------------
#       FOOTER
# -------------------------------------------------------
st.markdown("---")
st.write("Created by Abhishek Kumar using Streamlit 🚀")

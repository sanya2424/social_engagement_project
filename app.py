


import pandas as pd
import streamlit as st

st.set_page_config(page_title="Social Engagement Dashboard", layout="wide")

st.title("Data-Driven Social Engagement Initiative")

data_path = "outputs/cleaned_structured_dataset.csv"

try:
    df = pd.read_csv(data_path)
except FileNotFoundError:
    st.error("Please run `python main.py` first.")
    st.stop()

platforms = st.sidebar.multiselect(
    "Select Platform",
    sorted(df["Platform"].unique()),
    default=sorted(df["Platform"].unique()),
)

filtered = df[df["Platform"].isin(platforms)]

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Posts", len(filtered))
col2.metric("Total Views", int(filtered["Views"].sum()))
col3.metric("Total Engagement", int(filtered["Total_Engagement"].sum()))
col4.metric("Average Engagement Rate", f"{filtered['Engagement_Rate_Calculated'].mean():.2f}%")

st.subheader("Content Performance by Category")
category_chart = (
    filtered.groupby("Category")["Engagement_Rate_Calculated"]
    .mean()
    .sort_values(ascending=False)
)
st.bar_chart(category_chart)

st.subheader("Platform Performance")
platform_chart = (
    filtered.groupby("Platform")["Engagement_Rate_Calculated"]
    .mean()
    .sort_values(ascending=False)
)
st.bar_chart(platform_chart)

st.subheader("Relatability / Sentiment Analysis")
sentiment_chart = filtered["Relatability_Tag"].value_counts()
st.bar_chart(sentiment_chart)

st.subheader("Viral Coefficient by Content Type")
viral_chart = (
    filtered.groupby("Content_Type")["Viral_Coefficient"]
    .mean()
    .sort_values(ascending=False)
)
st.bar_chart(viral_chart)

st.subheader("Top Recommendations")
try:
    recommendations = pd.read_csv("outputs/recommendations.csv")
    st.dataframe(recommendations, use_container_width=True)
except FileNotFoundError:
    st.info("Recommendations file not found.")

st.subheader("Suggested Content Series")
try:
    content_series = pd.read_csv("outputs/content_series.csv")
    st.dataframe(content_series, use_container_width=True)
except FileNotFoundError:
    st.info("Content series file not found.")

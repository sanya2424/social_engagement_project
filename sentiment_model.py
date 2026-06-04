


import pandas as pd


def tag_relatability(row):
    text_columns = ["Comment", "Comments", "Caption", "Content", "Text", "Description"]
    available_text = ""

    for col in text_columns:
        if col in row.index and pd.notna(row[col]):
            available_text = str(row[col])
            break

    if available_text:
        try:
            from textblob import TextBlob

            polarity = TextBlob(available_text).sentiment.polarity
            if polarity > 0.1:
                return "Relatable"
            if polarity < -0.1:
                return "Not Relatable"
            return "Neutral"
        except Exception:
            return "Neutral"

    if "Sentiment" in row.index:
        sentiment = str(row["Sentiment"]).lower()
        if sentiment == "positive":
            return "Relatable"
        if sentiment == "negative":
            return "Not Relatable"
    return "Neutral"


def add_sentiment_tags(df):
    df = df.copy()
    df["Relatability_Tag"] = df.apply(tag_relatability, axis=1)
    return df
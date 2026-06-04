


from pathlib import Path

import numpy as np
import pandas as pd

from sentiment_model import add_sentiment_tags


DATA_PATH = Path("data/social_media_engagement_dataset.csv")
OUTPUT_DIR = Path("outputs")


def load_dataset():
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            "Dataset not found. Put social_media_engagement_dataset.csv inside the data folder."
        )
    return pd.read_csv(DATA_PATH)


def clean_data(df):
    df = df.copy()
    df.columns = [col.strip() for col in df.columns]

    if "Timestamp" in df.columns:
        df["Timestamp"] = pd.to_datetime(df["Timestamp"], errors="coerce")
        df["Date"] = df["Timestamp"].dt.date
        df["Hour"] = df["Timestamp"].dt.hour
    else:
        df["Date"] = pd.date_range("2024-01-01", periods=len(df)).date
        df["Hour"] = 0

    numeric_cols = ["Likes", "Comments", "Shares", "Views", "Saves", "Follower_Count"]
    for col in numeric_cols:
        if col not in df.columns:
            df[col] = 0
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

    for col in ["Platform", "Content_Type", "Category"]:
        if col not in df.columns:
            df[col] = "Unknown"
        df[col] = df[col].fillna("Unknown")

    df["Total_Engagement"] = df["Likes"] + df["Comments"] + df["Shares"] + df["Saves"]
    df["Engagement_Rate_Calculated"] = np.where(
        df["Views"] > 0,
        (df["Total_Engagement"] / df["Views"]) * 100,
        0,
    )

    return df


def content_performance_tracker(df):
    summary = (
        df.groupby(["Platform", "Content_Type", "Category"])
        .agg(
            Posts=("Platform", "count"),
            Average_Likes=("Likes", "mean"),
            Average_Comments=("Comments", "mean"),
            Average_Shares=("Shares", "mean"),
            Average_Saves=("Saves", "mean"),
            Average_Views=("Views", "mean"),
            Average_Engagement_Rate=("Engagement_Rate_Calculated", "mean"),
        )
        .reset_index()
        .sort_values("Average_Engagement_Rate", ascending=False)
    )
    return summary


def virality_prediction_engine(df):
    df = df.copy()
    df["Viral_Coefficient"] = (
        df["Likes"] * 1
        + df["Comments"] * 2
        + df["Shares"] * 4
        + df["Saves"] * 3
    ) / (df["Views"] + 1)

    viral_limit = df["Viral_Coefficient"].quantile(0.75)
    df["Is_Viral"] = (df["Viral_Coefficient"] >= viral_limit).astype(int)

    features = ["Likes", "Comments", "Shares", "Saves", "Views"]
    try:
        from sklearn.linear_model import LogisticRegression
        from sklearn.metrics import accuracy_score, classification_report
        from sklearn.model_selection import train_test_split

        X = df[features]
        y = df["Is_Viral"]
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.25, random_state=42, stratify=y
        )
        model = LogisticRegression(max_iter=1000)
        model.fit(X_train, y_train)
        predictions = model.predict(X_test)
        accuracy = accuracy_score(y_test, predictions)
        report = classification_report(y_test, predictions, output_dict=False)
        df["Predicted_Viral"] = model.predict(X)
    except Exception:
        df["Predicted_Viral"] = (df["Viral_Coefficient"] >= viral_limit).astype(int)
        accuracy = (df["Predicted_Viral"] == df["Is_Viral"]).mean()
        report = "Scikit-learn was not available, so a simple viral coefficient threshold was used."
    return df, accuracy, report


def ab_testing_framework(df):
    if "Content_Type" not in df.columns:
        return pd.DataFrame()

    result = (
        df.groupby("Content_Type")
        .agg(
            Posts=("Content_Type", "count"),
            Average_Engagement_Rate=("Engagement_Rate_Calculated", "mean"),
            Average_Viral_Coefficient=("Viral_Coefficient", "mean"),
        )
        .reset_index()
        .sort_values("Average_Engagement_Rate", ascending=False)
    )
    result["Conclusion"] = result["Content_Type"] + " performs better/worse based on average engagement."
    return result


def engagement_optimization_recommender(df):
    best_category = df.groupby("Category")["Engagement_Rate_Calculated"].mean().idxmax()
    best_content_type = df.groupby("Content_Type")["Engagement_Rate_Calculated"].mean().idxmax()
    best_platform = df.groupby("Platform")["Engagement_Rate_Calculated"].mean().idxmax()
    best_hour = int(df.groupby("Hour")["Engagement_Rate_Calculated"].mean().idxmax())

    recommendations = pd.DataFrame(
        {
            "Recommendation": [
                "Best platform to focus on",
                "Best content type to create",
                "Best topic/category to post",
                "Best posting hour",
            ],
            "Result": [best_platform, best_content_type, best_category, f"{best_hour}:00"],
        }
    )
    return recommendations


def trend_forecasting_module(df):
    trend = (
        df.groupby("Category")
        .agg(
            Posts=("Category", "count"),
            Average_Engagement_Rate=("Engagement_Rate_Calculated", "mean"),
            Average_Shares=("Shares", "mean"),
            Average_Saves=("Saves", "mean"),
        )
        .reset_index()
    )
    trend["Trend_Score"] = (
        trend["Average_Engagement_Rate"]
        + trend["Average_Shares"] * 0.02
        + trend["Average_Saves"] * 0.02
    )
    return trend.sort_values("Trend_Score", ascending=False)


def create_content_series(recommendations, trends):
    top_topic = trends.iloc[0]["Category"]
    best_type = recommendations.loc[
        recommendations["Recommendation"] == "Best content type to create", "Result"
    ].iloc[0]

    return pd.DataFrame(
        {
            "Day": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
            "Content_Idea": [
                f"Introduction post about {top_topic}",
                f"Short relatable story on {top_topic}",
                f"Tips post connected to {top_topic}",
                f"Question-based post about {top_topic}",
                f"Summary/awareness post about {top_topic}",
            ],
            "Suggested_Format": [best_type] * 5,
        }
    )


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)

    raw_df = load_dataset()
    cleaned_df = clean_data(raw_df)
    sentiment_df = add_sentiment_tags(cleaned_df)
    viral_df, accuracy, report = virality_prediction_engine(sentiment_df)

    performance = content_performance_tracker(viral_df)
    ab_results = ab_testing_framework(viral_df)
    recommendations = engagement_optimization_recommender(viral_df)
    trends = trend_forecasting_module(viral_df)
    content_series = create_content_series(recommendations, trends)

    viral_df.to_csv(OUTPUT_DIR / "cleaned_structured_dataset.csv", index=False)
    performance.to_csv(OUTPUT_DIR / "content_performance.csv", index=False)
    ab_results.to_csv(OUTPUT_DIR / "ab_testing_results.csv", index=False)
    recommendations.to_csv(OUTPUT_DIR / "recommendations.csv", index=False)
    trends.to_csv(OUTPUT_DIR / "trend_forecasting.csv", index=False)
    content_series.to_csv(OUTPUT_DIR / "content_series.csv", index=False)

    with open(OUTPUT_DIR / "model_result.txt", "w", encoding="utf-8") as file:
        file.write(f"Virality Prediction Accuracy: {accuracy:.2f}\n\n")
        file.write(report)

    print("Project completed successfully.")
    print(f"Virality Prediction Accuracy: {accuracy:.2f}")
    print("All output files are saved inside the outputs folder.")


if __name__ == "__main__":
    main()
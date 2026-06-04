


# Data-Driven Social Engagement Initiative

This is a simple student-friendly version of the major project based only on the given PDF.

## What This Project Includes

1. Content Performance Tracker
2. Virality Prediction Engine
3. Audience Sentiment Analyzer
4. A/B Testing Framework
5. Engagement Optimization Recommender
6. Growth Visualization Dashboard
7. Trend Forecasting Module

## Files

- `main.py` - runs the complete project
- `sentiment_model.py` - simple NLP sentiment/relatability tagging
- `app.py` - Streamlit dashboard
- `database_schema.sql` - simple MySQL table structure
- `project_report.md` - explanation for submission
- `data/social_media_engagement_dataset.csv` - dataset
- `outputs/` - cleaned dataset and results

## How To Run

Open this folder in VS Code, then open Terminal and run:

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python main.py
streamlit run app.py
```

## Simple Explanation

This project analyzes social media posts to find which platforms, content types, and topics create better engagement. It calculates engagement rate and viral coefficient, tags posts as relatable or neutral, compares content types, recommends the best content strategy, and shows the results in a dashboard.
import pandas as pd
from transformers import pipeline

# Load dataset (convert your Excel to CSV first)
df = pd.read_csv("emails.csv")

# Sentiment Analysis
sentiment_analyzer = pipeline("sentiment-analysis")

def categorize_priority(text):
    urgent_keywords = ["immediately", "urgent", "critical", "cannot access", "blocked", "downtime"]
    for word in urgent_keywords:
        if word.lower() in text.lower():
            return "Urgent"
    return "Not Urgent"

def analyze_emails():
    results = []
    for _, row in df.iterrows():
        subject = str(row['subject'])
        body = str(row['body'])
        full_text = subject + " " + body

        sentiment = sentiment_analyzer(full_text[:500])[0]['label']
        priority = categorize_priority(full_text)

        results.append({
            "sender": row['sender'],
            "subject": subject,
            "body": body,
            "sentiment": sentiment,
            "priority": priority
        })
    return results

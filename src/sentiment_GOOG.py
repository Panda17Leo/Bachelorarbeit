from transformers import AutoTokenizer, AutoModelForSequenceClassification, pipeline
import pandas as pd
from tqdm import tqdm

# vars
news_file_path = 'data/news_new.parquet'
date_start = '2018-07-01'

# Laden von FinBERT und Erstellen der Pipeline
tokenizer = AutoTokenizer.from_pretrained("ProsusAI/finbert")
model = AutoModelForSequenceClassification.from_pretrained("ProsusAI/finbert")
pipeline = pipeline("sentiment-analysis", model=model, tokenizer=tokenizer)

# Einlesen der News-Datei und Filtern auf Ticker GOOGL/GOOG und Datum
news = pd.read_parquet(news_file_path, engine='pyarrow')
news['Date'] = pd.to_datetime(news['Date'])
news_GOOG = news[(news['Stock_symbol'].isin(['GOOGL', 'GOOG'])) & (news['Date'] >= date_start)].copy()
news_GOOG = news_GOOG.reset_index(drop=True)

# Durchführen der Sentiment-Analyse
dates = news_GOOG['Date'].tolist() 
summaries = news_GOOG['Lexrank_summary'].fillna("").tolist()
results = []
for date, summary in tqdm(zip(dates, summaries), total=len(dates)):
    if summary:
        result = pipeline(summary,truncation=True, max_length=512)
        results.append({'Date': date, 'Lexrank_summary': summary, 'Sentiment': result[0]['label'], 'Score': result[0]['score']})
    else:
        results.append({'Date': date, 'Lexrank_summary': summary, 'Sentiment': None, 'Score': None})

# Speichern der Ergebnisse als Parquet-Datei
sentiment_result = pd.DataFrame(results)
sentiment_result['Date'] = pd.to_datetime(sentiment_result['Date'])
sentiment_result.to_parquet('data/news_GOOG_sentiment.parquet', engine='pyarrow', index=False)

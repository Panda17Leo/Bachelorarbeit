from transformers import AutoTokenizer, AutoModelForSequenceClassification, pipeline
import pandas as pd
from tqdm import tqdm

# vars
news_file_path = 'data/news_new.parquet'
date_start = '2021-08-01'

# Laden von FinBERT und Erstellen der Pipeline
tokenizer = AutoTokenizer.from_pretrained("ProsusAI/finbert")
model = AutoModelForSequenceClassification.from_pretrained("ProsusAI/finbert")
pipeline = pipeline("sentiment-analysis", model=model, tokenizer=tokenizer)

# Einlesen der News-Datei und Filtern auf Ticker NVDA und Datum
news = pd.read_parquet(news_file_path, engine='pyarrow')
news['Date'] = pd.to_datetime(news['Date'])
news_NVDA = news[(news['Stock_symbol'] == 'NVDA') & (news['Date'] >= date_start)].copy()
news_NVDA = news_NVDA.reset_index(drop=True)

# Durchführen der Sentiment-Analyse
dates = news_NVDA['Date'].tolist() 
summaries = news_NVDA['Lexrank_summary'].fillna("").tolist()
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
sentiment_result.to_parquet('data/news_NVDA_sentiment.parquet', engine='pyarrow', index=False)

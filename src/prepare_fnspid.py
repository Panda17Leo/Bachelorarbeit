import pandas as pd

chunk_size = 50000
chunks = []
for chunk in pd.read_csv("data/raw/nasdaq_exteral_data.csv", chunksize=chunk_size, sep=",", quotechar='"', encoding="ISO-8859-1"):
    filtered_chunk = chunk[chunk['Stock_symbol'].isin(['AAPL', 'MSFT', 'GOOGL', 'GOOG', 'AMZN', 'NVDA'])]
    chunks.append(filtered_chunk)

news = pd.concat(chunks, ignore_index=True)
news.to_parquet('data/news_new.parquet')
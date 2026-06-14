# Multilingual Text Preprocessor

A web-based NLP tool that preprocesses English and Arabic text using a FastAPI backend and interactive GUI, packaged in a single Docker container.

## How to Run

### Using Docker
docker pull habibawahba/text-preprocessor:latest
docker run -p 8000:8000 habibawahba/text-preprocessor:latest

Open browser at: http://localhost:8000

### Using Python locally
pip install -r requirements.txt
python -m uvicorn main:app --reload --port 8000

## Features
- English preprocessing: tokenization, stopword removal, lemmatization, stemming
- Arabic preprocessing: normalization, stopword removal, stemming
- Removes URLs, emails, mentions, hashtags, emojis
- Smart stopword removal — negation words never removed
- Interactive GUI with side-by-side results
- 4 log files: app, error, access, preprocessing

## API
POST http://localhost:8000/api/preprocess

Request:
{
  "text": "The cats are running",
  "language": "en",
  "lowercase": true,
  "remove_stopwords": true,
  "lemmatize": true
}

Response:
{
  "original_text": "The cats are running",
  "preprocessed_text": "cat running",
  "tokens": ["cat", "running"],
  "preprocessing_steps": ["lowercased", "removed_stopwords", "lemmatized"]
}

## Docker Hub
https://hub.docker.com/r/habibawahba/text-preprocessor

## Tech Stack
- FastAPI
- NLTK (English NLP)
- PyArabic (Arabic NLP)
- Pydantic
- Docker
# 02 - URL Shortener

A minimal URL shortener built with Flask and SQLite.

## Features

- Shorten any long URL to a 6-character code
- Automatic redirection from short code to original URL
- SQLite persistence
- Base62 encoding for compact short codes

## Setup

```bash
cd 02-url-shortener
pip install -r requirements.txt
python app.py
```

## Usage

1. Open `http://localhost:5000`
2. Enter a long URL and click "Shorten"
3. Use the generated short URL or share it

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | HTML form for URL shortening |
| `/shorten` | POST | Submit a URL to shorten |
| `/<short_code>` | GET | Redirect to original URL |

## Project Structure

```
02-url-shortener/
├── app.py            # Flask application
├── requirements.txt  # Python dependencies
└── README.md         # Documentation
```

## Database Schema

```sql
CREATE TABLE urls (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    short_code TEXT UNIQUE NOT NULL,
    long_url TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## Requirements

- Python 3.8+
- Flask 3.0+

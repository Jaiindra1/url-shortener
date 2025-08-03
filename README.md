# URL Shortener API

A simple Flask-based URL shortening service built for the Retain coding challenge.

## Features

- Shorten long URLs to a 6-character alphanumeric code
- Redirect from short code to original URL
- Track click counts
- View analytics for each short code
- In-memory data storage (no external DB required)
- Fully tested with `pytest`

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Application

```bash
python -m flask --app app.main run
```

API will be available at: `http://localhost:5000`

### 3. Run Tests

```bash
python -m pytest tests/test_basic.py --tb=short -q
```

## API Endpoints

### ✅ Health Check

- `GET /`
- `GET /api/health`

### 🔗 Shorten a URL

- `POST /api/shorten`

```json
{ "url": "https://example.com/very/long/url" }
```

- **Response:**

```json
{ "short_code": "abc123", "short_url": "http://localhost:5000/abc123" }
```

### 🔁 Redirect

- `GET /<short_code>`
- Redirects to the original long URL

### 📊 Analytics

- `GET /api/stats/<short_code>`
- **Response:**

```json
{
  "url": "https://example.com/very/long/url",
  "clicks": 5,
  "created_at": "2024-01-01T10:00:00"
}
```

## Technical Notes

- Only valid HTTP/HTTPS/FTP URLs are accepted
- Codes are 6-character, case-sensitive, alphanumeric
- Data is stored in-memory using a thread-safe dictionary (no external database)



# 🚀 Page Pulse

Page Pulse is a web application that audits a webpage and provides basic SEO and accessibility insights. Users can enter a website URL, and the application returns useful metrics such as page title, meta description, H1 count, images missing alt text, response time, HTTP status, and approximate word count.

---

## Features

- Audit any publicly accessible webpage
- Display HTTP status code
- Measure response time
- Extract page title
- Extract meta description
- Count H1 tags
- Count images missing `alt` attributes
- Calculate approximate word count
- Responsive React frontend
- FastAPI backend with REST API

---

## Tech Stack

### Frontend
- React
- Vite
- Axios
- CSS

### Backend
- FastAPI
- httpx
- BeautifulSoup4
- Pydantic

### Testing
- pytest

---

## Project Structure

```text
page-pulse/
│
├── backend/
│   ├── main.py
│   ├── utils.py
│   ├── requirements.txt
│   └── tests/
│       └── test_utils.py
│
├── frontend/
│   ├── src/
│   ├── package.json
│   └── ...
│
└── README.md
```

---

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/Lovishka/pagepulse
cd page-pulse
```

---

### 2. Backend Setup

```bash
cd backend

python -m venv venv
```

Windows

```bash
.\venv\Scripts\activate
```

Mac/Linux

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the API

```bash
python -m uvicorn main:app --reload
```

API Documentation

```
http://127.0.0.1:8000/docs
```

---

### 3. Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Frontend

```
http://localhost:5173
```

---

## Running Tests

```bash
cd backend
pytest
```

---

# API Contract

## POST /audit

### Request

```json
{
  "url": "https://example.com"
}
```

### Successful Response

```json
{
  "status": 200,
  "response_time_ms": 145,
  "title": "Example Domain",
  "meta_description": "Example description",
  "h1_count": 1,
  "images_missing_alt": 0,
  "word_count": 34
}
```

### Possible Errors

| Status Code | Description |
|-------------|-------------|
|400|Invalid request|
|415|URL does not return HTML|
|502|Website unreachable|
|504|Request timeout|

---

# Design Decisions

## 1. FastAPI

FastAPI was selected because it provides automatic request validation through Pydantic, generates interactive API documentation using Swagger, and is lightweight for building REST APIs.

---

## 2. BeautifulSoup

BeautifulSoup was chosen for HTML parsing because it is simple, reliable, and well suited for extracting metadata, headings, and image attributes without requiring a browser.

---

## 3. Utility Functions

The parsing logic was separated into utility functions (`utils.py`) instead of keeping everything inside the API endpoint. This improves readability, makes the code easier to maintain, and allows each parsing function to be tested independently using pytest.

---

# Future Improvements

If more development time were available, the following features could be added:

- Lighthouse performance audit
- Broken link detection
- Accessibility score
- Canonical tag analysis
- Open Graph metadata extraction
- Sitemap analysis
- SEO score calculation

---

# Author

Lovishka Sakuja
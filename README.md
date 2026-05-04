# Short-URL Service (FastAPI)

## Description

- A lightweight URL shortener built using FastAPI that converts long URLs into short links, supports redirection, and tracks usage statistics.

- This project is implemented without using any third-party URL shortening services.

## Features

- Shorten long URLs
- Redirect to original URL
- Track click count
- In-memory storage (use of data dictionary)
- Input validation using Pydantic

## Architecture

- API Layer → FastAPI routes
- Service Layer → Business logic
- Store Layer → In-memory dictionary
- Utility Layer → Short code generation

## Tech Stack

- Python
- FastAPI
- Uvicorn

## Run Locally

```bash
git clone https://github.com/shilpakha/short-url.git
cd short-url

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
uvicorn app.main:app --reload
```

## API Usage

## Shorten URL

```bash
curl -X POST http://127.0.0.1:8000/shorten \
-H "Content-Type: application/json" \
-d '{"long_url": "https://example.com"}'
```

## Redirect

```bash
http://127.0.0.1:8000/{short_code}
```

## Get Stats

```bash
curl http://127.0.0.1:8000/stats/{short_code}
```

## Limitations

- Data is stored in-memory (lost on restart)
- No authentication
- No persistence layer

## Future Improvements

- Add persistent storage (Redis / DB)
- Custom short URLs
- Expiry (TTL)
- Rate limiting

## No Third-Party Services

This project does not use Bitly, TinyURL, or any external shortening APIs.
All functionality is implemented from scratch.

## API Docs

Interactive API documentation available at:

http://127.0.0.1:8000/docs
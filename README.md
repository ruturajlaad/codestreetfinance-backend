# CodeStreet Finance Backend

FastAPI backend for CodeStreet Finance platform.

## Setup

1. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment:
```bash
cp .env.example .env
# Edit .env with your settings
```

4. Add LinkedIn URLs:
Edit `app/data/linkedin_urls.py` and add your LinkedIn post URLs.

5. Run the server:
```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

## API Endpoints

- `GET /` - Root endpoint
- `GET /health` - Health check
- `GET /posts` - Fetch LinkedIn posts with OG metadata
- `GET /magic-formula` - Calculate Magic Formula rankings

## Docker

Build and run with Docker:
```bash
docker build -t codestreetfinance-backend .
docker run -p 8000:8000 codestreetfinance-backend
```


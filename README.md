# Sentiment Analysis API

A real-time sentiment analysis web application built with FastAPI and Hugging Face Transformers.

## Features

- 🎭 Real-time emotion detection (joy, sadness, anger, fear, love, surprise, disgust)
- 🚀 Fast API built with FastAPI
- 🐳 Docker containerized
- 💻 Beautiful web interface
- 📊 Detailed emotion breakdown with confidence scores

## Quick Start

### Local Development

1. **Clone and setup:**
```bash
git clone <your-repo-url>
cd sentiment-analysis-app
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

2. **Run the app:**
```bash
cd app
python main.py
```

3. **Open browser:** http://localhost:8000

### Docker Deployment

1. **Build and run:**
```bash
docker-compose up --build
```

2. **Access:** http://localhost:8000

## Project Structure

```
sentiment-analysis-app/
├── app/
│   ├── main.py           # FastAPI application
│   ├── model.py          # Sentiment analyzer
│   └── static/
│       └── index.html    # Frontend
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## API Endpoints

- **GET /** - Web interface
- **POST /analyze** - Analyze sentiment
  ```json
  {
    "text": "I love this!"
  }
  ```
- **GET /health** - Health check

## Model

Uses `j-hartmann/emotion-english-distilroberta-base` from Hugging Face for emotion classification.

## License

MIT
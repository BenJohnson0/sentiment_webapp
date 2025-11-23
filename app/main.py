from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from model import SentimentAnalyzer
import uvicorn

app = FastAPI(title="Sentiment Analysis API")

# Initialize model (loads once at startup)
analyzer = SentimentAnalyzer()

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

class TextInput(BaseModel):
    text: str

class SentimentResponse(BaseModel):
    text: str
    sentiment: str
    emotions: dict
    confidence: float

@app.get("/")
async def read_root():
    return FileResponse("static/index.html")

@app.post("/analyze", response_model=SentimentResponse)
async def analyze_sentiment(input_data: TextInput):
    if not input_data.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")
    
    if len(input_data.text) > 500:
        raise HTTPException(status_code=400, detail="Text too long (max 500 characters)")
    
    result = analyzer.analyze(input_data.text)
    return result

@app.get("/health")
async def health_check():
    return {"status": "healthy", "model_loaded": analyzer.model is not None}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
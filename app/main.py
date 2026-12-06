from fastapi import FastAPI
from app.schemas import SignDesignRequest
from app.engineering import analyze_sign

app = FastAPI(
title="Hoosh Bartar Sign Designer AI",
description="AI engineering assistant for sign design and production analysis",
version="0.1.0"
)

@app.get("/")
def home():
return {
"project": "Hoosh Bartar Sign Designer AI",
"status": "running",
"message": "دستیار مهندسی تابلوسازی هوش برتر آماده است."
}

@app.get("/health")
def health():
return {"status": "healthy"}

@app.post("/design/analyze")
def design_analyze(request: SignDesignRequest):
return analyze_sign(request)

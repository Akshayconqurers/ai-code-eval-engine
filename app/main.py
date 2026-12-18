from fastapi import FastAPI, HTTPException
from app.schemas import CodeAnalysisRequest, ComplexityAnalysisResponse
from app.llm_service import analyze_code_complexity

app = FastAPI(
    title="AI Code Complexity & Evaluation Engine",
    description="Structured LLM code analysis with sandbox execution and observability",
    version="0.1.0"
)

@app.get("/health")
def health_check():
    return {"status": "healthy", "stage": "week-1-fastapi-pydantic"}

@app.post("/analyze", response_model=ComplexityAnalysisResponse)
def analyze_endpoint(payload: CodeAnalysisRequest):
    try:
        result = analyze_code_complexity(payload.language, payload.code)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

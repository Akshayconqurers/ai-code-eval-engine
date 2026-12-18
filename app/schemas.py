from pydantic import BaseModel, Field

class CodeAnalysisRequest(BaseModel):
    language: str = Field(..., example="python", description="Programming language of the snippet")
    code: str = Field(..., min_length=5, description="Source code to analyze")

class ComplexityAnalysisResponse(BaseModel):
    time_complexity: str = Field(..., description="Big-O time complexity, e.g., O(n log n)")
    space_complexity: str = Field(..., description="Big-O auxiliary space complexity, e.g., O(1)")
    bottleneck_line: str = Field(..., description="The specific loop or operation driving the complexity")
    explanation: str = Field(..., description="Concise step-by-step reasoning")
    optimization_tip: str = Field(..., description="One actionable way to improve time or space efficiency")

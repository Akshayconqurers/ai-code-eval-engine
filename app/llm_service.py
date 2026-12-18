import os
from openai import OpenAI
from dotenv import load_dotenv
from app.schemas import ComplexityAnalysisResponse

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_code_complexity(language: str, code: str) -> ComplexityAnalysisResponse:
    system_prompt = (
        "You are a senior algorithms engineer. Analyze the provided code snippet "
        "for worst-case time and space complexity. Be precise and concise."
    )

    completion = client.beta.chat.completions.parse(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Language: {language}\n\nCode:\n{code}"}
        ],
        response_format=ComplexityAnalysisResponse,
        temperature=0.1,  # Low temperature for deterministic, analytical grading
    )

    return completion.choices[0].message.parsed

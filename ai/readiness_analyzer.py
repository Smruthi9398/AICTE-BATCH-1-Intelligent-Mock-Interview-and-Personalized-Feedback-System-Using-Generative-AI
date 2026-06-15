from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(
    api_key=API_KEY
)

def analyze_readiness(interview_data):

    prompt = f"""
You are an expert placement trainer.

Analyze the following interview history:

{interview_data}

Provide:

1. Overall Readiness Score (0-100)
2. Technical Skills Score
3. Communication Skills Score
4. Problem Solving Score
5. Strong Areas
6. Weak Areas
7. Placement Status
8. Suggestions for Improvement

IMPORTANT:
- Do NOT include Date of Analysis.
- Do NOT include any year.
- Do NOT include any month.
- Do NOT include any date.
- Do NOT generate a report title containing a date.
- Return only the report.

Return in a neat report format.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text
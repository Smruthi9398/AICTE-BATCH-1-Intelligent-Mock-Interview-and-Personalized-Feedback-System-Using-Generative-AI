from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=API_KEY)

def generate_questions(resume_text):

    prompt = f"""
You are a senior technical interviewer.

Analyze the following resume carefully:

{resume_text}

Generate interview questions in the following format:

TECHNICAL QUESTIONS
- Generate 5 technical questions based on the candidate's skills.

PROJECT QUESTIONS
- Generate 5 project-related questions based on projects mentioned in the resume.

HR QUESTIONS
- Generate 3 HR questions.

ADVANCED QUESTIONS
- Generate 2 challenging questions to test deep understanding.

Rules:
1. Questions must be personalized according to the resume.
2. Do not provide answers.
3. Return only questions.
4. Make questions suitable for campus placements and technical interviews.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text
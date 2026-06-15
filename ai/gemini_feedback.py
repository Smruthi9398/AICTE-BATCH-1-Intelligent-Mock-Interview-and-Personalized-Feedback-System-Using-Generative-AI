from google import genai

API_KEY = "AIzaSyALJZxvXWHfxogWqEHVX8M5JYlYdpgLKyU"

client = genai.Client(
    api_key=API_KEY
)

def evaluate_answer(
        question,
        answer
):

    prompt = f"""
You are a technical interviewer.

Question:
{question}

Candidate Answer:
{answer}

Evaluate the answer.

Give:

1. Score out of 10
2. Strengths
3. Weaknesses
4. Suggested Better Answer

Keep response professional.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text
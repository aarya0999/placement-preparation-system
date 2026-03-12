import os
import json
import random
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_quiz_questions(topics, difficulty="medium", num_questions=5):
    """
    Generate random quiz questions using OpenAI.
    Ensures exact number of unique questions are returned.
    """
    import json, random, time

    questions = []
    max_retries = 3  # try multiple times if missing

    while len(questions) < num_questions and max_retries > 0:
        remaining = num_questions - len(questions)
        random_seed = random.randint(1000, 9999)
        prompt = (
            f"Generate {remaining} {difficulty}-level multiple-choice questions "
            f"on the topics: {', '.join(topics)}. "
            f"Each run must produce different questions (seed={random_seed}). "
            "Return JSON array only, no explanations.\n"
            "Each item must have: 'topic', 'question', 'options' (4 unique), and 'answer'."
        )

        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a quiz generator that returns valid JSON only."},
                    {"role": "user", "content": prompt},
                ],
                temperature=0.8,
            )

            content = response.choices[0].message.content.strip()
            new_questions = json.loads(content)

            # Validate JSON list
            if isinstance(new_questions, dict):
                new_questions = [new_questions]
            if not isinstance(new_questions, list):
                raise ValueError("Invalid JSON format")

            # Add unique questions only
            for q in new_questions:
                if q not in questions and len(questions) < num_questions:
                    questions.append(q)

        except Exception as e:
            print("Error during generation:", e)
            max_retries -= 1
            time.sleep(2)

    # Final safety: ensure exact count
    if len(questions) > num_questions:
        questions = questions[:num_questions]

    return questions



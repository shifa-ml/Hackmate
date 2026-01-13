import google.generativeai as genai
import os
import time
from dotenv import load_dotenv
from google.api_core.exceptions import ResourceExhausted

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

FREE_MODELS = [
    "models/gemini-flash-latest",
    "models/gemini-2.0-flash",
    "models/gemini-2.0-flash-lite",
    "models/gemma-3-4b-it",
    "models/gemma-3-1b-it"
]

def gemini_response(prompt):
    last_error = None

    for model_name in FREE_MODELS:
        try:
            model = genai.GenerativeModel(model_name)
            response = model.generate_content(prompt)
            return response.text

        except ResourceExhausted as e:
            last_error = f"Quota exhausted for {model_name}"
            time.sleep(1)  # brief cooldown
            continue

        except Exception as e:
            last_error = str(e)
            continue

    return (
        "⚠️ All free AI models are temporarily rate-limited.\n\n"
        "Please wait ~30–60 seconds and try again.\n\n"
        f"Last error: {last_error}"
    )
def calculate_progress(tasks: dict):
    completed = sum(tasks.values())
    total = len(tasks)
    return completed / total



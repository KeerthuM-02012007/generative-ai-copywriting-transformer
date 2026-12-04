import os
import time
import streamlit as st

from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai import errors

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    try:
        API_KEY = st.secrets["GEMINI_API_KEY"]
    except Exception:
        API_KEY = None

if not API_KEY:
    raise ValueError("Gemini API key is missing.")

client = genai.Client(api_key=API_KEY)

# Use a lightweight Flash model
MODEL_NAME = "gemini-3.5-flash-lite"


def generate_content(prompt, temperature=0.7, top_p=0.9):

    for attempt in range(3):

        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=temperature,
                    top_p=top_p,
                    max_output_tokens=250
                )
            )

            if not response.text:
                raise ValueError("Gemini returned an empty response.")

            return response.text

        except errors.ServerError as e:

            if e.code == 503 and attempt < 2:
                time.sleep(2 ** (attempt + 1))
                continue

            raise

    raise RuntimeError("Gemini is temporarily unavailable.")
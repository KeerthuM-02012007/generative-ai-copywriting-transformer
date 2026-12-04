import asyncio
from google import genai
from google.genai import types
import os

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

semaphore = asyncio.Semaphore(3)

async def generate_one(prompt):

    async with semaphore:

        for attempt in range(3):
            try:
                response = await client.aio.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        temperature=0.7,
                        top_p=0.9,
                        max_output_tokens=500
                    )
                )

                return response.text

            except Exception:
                if attempt == 2:
                    raise

                await asyncio.sleep(2 ** attempt)


async def generate_multiple(prompts):

    results = await asyncio.gather(
        *(generate_one(p) for p in prompts),
        return_exceptions=True
    )

    return results

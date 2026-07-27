import os

from dotenv import load_dotenv
from fastapi import FastAPI, Query
from groq import Groq

load_dotenv()

app = FastAPI(title="Groq AI Agent", version="1.0.0")

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


@app.get("/")
def home():
    return {"message": "Groq AI Agent is Running 🚀"}


@app.get("/chat")
def chat(message: str = Query(...)):
    if not os.getenv("GROQ_API_KEY"):
        return {"error": "GROQ_API_KEY is not set"}

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": message}],
    )

    return {"reply": response.choices[0].message.content}

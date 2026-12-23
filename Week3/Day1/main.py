import os
from dotenv import load_dotenv
from google import genai
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

load_dotenv()

app = FastAPI()

client =  genai.Client(
    api_key = os.getenv("GEMINI_API_KEY")
)

class PromptRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=5000)

@app.get("/")
def home():
    return{"message": "GEMINI AI API IS RUNNING"}

@app.post("/ask-ai")
def ask_ai(request: PromptRequest):
    try:
        response = client.interactions.create(
            model=os.getenv("GEMINI_MODEL"),
            input=request.prompt
        )
        return{
            "prompt": request.prompt,
            "response": response.output_text
        }
    
    except Exception:
        raise HTTPException(
            status_code=504,
            detail="Failed to get Response"
        )
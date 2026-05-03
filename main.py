import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from google import genai
from google.genai import types
from models import ExtractionResponse

app = FastAPI(
    title="Invoice & Receipt Extractor API",
    description="Extracts structured JSON data from raw text or OCR data using AI.",
    version="1.0.0"
)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise RuntimeError("Missing GEMINI_API_KEY environment variable.")

client = genai.Client(api_key=GEMINI_API_KEY)

class ExtractionRequest(BaseModel):
    text_content: str

@app.post("/v1/extract", response_model=ExtractionResponse)
async def extract_invoice_data(request: ExtractionRequest):
    if not request.text_content.strip():
        raise HTTPException(status_code=400, detail="Text content cannot be empty.")

    prompt = f"""
    You are an expert OCR and invoice data processing agent. 
    Analyze the following messy invoice/receipt text and extract all required structured data accurately.
    Ensure that the line items sum up correctly to the grand total.
    
    RAW TEXT CONTENT:
    {request.text_content}
    """

    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=ExtractionResponse,
                temperature=0.1
            ),
        )
        
        # We parse the text directly into our Pydantic model here.
        # This prevents FastAPI from seeing it as a raw string.
        validated_data = ExtractionResponse.model_validate_json(response.text)
        return validated_data

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Extraction failed: {str(e)}")

@app.get("/")
def read_root():
    return {"message": "Invoice Extractor API is live. Use /v1/extract to process data."}
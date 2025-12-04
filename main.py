from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="NLLB-200 Translation API",
    description="FastAPI service for NLLB-200-3.3B multilingual translation model",
    version="1.0.0"
)

# Global variables for model and tokenizer
model = None
tokenizer = None
device = "cuda" if torch.cuda.is_available() else "cpu"

class TranslationRequest(BaseModel):
    text: str = Field(..., description="Text to translate", min_length=1)
    source_lang: str = Field(..., description="Source language code (e.g., 'eng_Latn', 'spa_Latn')")
    target_lang: str = Field(..., description="Target language code (e.g., 'eng_Latn', 'spa_Latn')")
    max_length: Optional[int] = Field(512, description="Maximum length of generated translation", ge=1, le=1024)

class TranslationResponse(BaseModel):
    translated_text: str
    source_lang: str
    target_lang: str

@app.on_event("startup")
async def load_model():
    """Load the NLLB-200-3.3B model and tokenizer on startup"""
    global model, tokenizer
    try:
        logger.info(f"Loading NLLB-200-3.3B model on device: {device}")
        model_name = "facebook/nllb-200-3.3B"
        
        tokenizer = AutoTokenizer.from_pretrained(model_name)
        model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
        model = model.to(device)
        model.eval()
        
        logger.info("Model loaded successfully")
    except Exception as e:
        logger.error(f"Error loading model: {str(e)}")
        raise

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "NLLB-200 Translation API",
        "status": "running",
        "model": "facebook/nllb-200-3.3B",
        "device": device
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "model_loaded": model is not None and tokenizer is not None
    }

@app.post("/translate", response_model=TranslationResponse)
async def translate(request: TranslationRequest):
    """
    Translate text from source language to target language using NLLB-200-3.3B
    
    Language codes should follow the format: 'eng_Latn', 'spa_Latn', etc.
    Common language codes:
    - English: eng_Latn
    - Spanish: spa_Latn
    - French: fra_Latn
    - German: deu_Latn
    - Arabic: arb_Arab
    - Chinese: zho_Hans
    - Hindi: hin_Deva
    - And 193 more languages...
    """
    if model is None or tokenizer is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    try:
        # Set source and target language tokens
        tokenizer.src_lang = request.source_lang
        
        # Tokenize input
        inputs = tokenizer(
            request.text,
            return_tensors="pt",
            padding=True,
            truncation=True,
            max_length=512
        ).to(device)
        
        # Generate translation
        with torch.no_grad():
            translated_tokens = model.generate(
                **inputs,
                forced_bos_token_id=tokenizer.lang_code_to_id[request.target_lang],
                max_length=request.max_length,
                num_beams=5,
                early_stopping=True
            )
        
        # Decode translation
        translated_text = tokenizer.batch_decode(
            translated_tokens,
            skip_special_tokens=True
        )[0]
        
        return TranslationResponse(
            translated_text=translated_text,
            source_lang=request.source_lang,
            target_lang=request.target_lang
        )
    
    except KeyError as e:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid language code. Error: {str(e)}"
        )
    except Exception as e:
        logger.error(f"Translation error: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Translation failed: {str(e)}"
        )

@app.get("/languages")
async def get_supported_languages():
    """Get list of supported language codes"""
    if tokenizer is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    try:
        lang_codes = list(tokenizer.lang_code_to_id.keys())
        return {
            "supported_languages": lang_codes,
            "total_languages": len(lang_codes)
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error retrieving language codes: {str(e)}"
        )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)


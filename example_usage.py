"""
Example usage of NLLB Translation API on RunPod
"""
import requests
import json
import logging
import time

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger(__name__)

# Your RunPod serverless endpoint
RUNPOD_URL = "https://api.runpod.ai/v2/jhnnjdmrjbdvjy/run"

def translate_text(text: str, source_lang: str, target_lang: str):
    """
    Simple function to translate text
    
    Args:
        text: Text to translate
        source_lang: Source language code (e.g., 'eng_Latn', 'urd_Arab')
        target_lang: Target language code (e.g., 'eng_Latn', 'urd_Arab')
    """
    url = f"{RUNPOD_URL}/translate"
    start_time = time.time()
    
    payload = {
        "text": text,
        "source_lang": source_lang,
        "target_lang": target_lang,
        "max_length": 512
    }
    
    headers = {
        "Content-Type": "application/json"
    }
    
    logger.info(f"Translating text from {source_lang} to {target_lang}")
    logger.debug(f"Text: {text[:50]}{'...' if len(text) > 50 else ''}")
    logger.debug(f"Request URL: {url}")
    
    try:
        logger.debug("Sending translation request")
        response = requests.post(url, json=payload, headers=headers, timeout=120)
        
        elapsed_time = time.time() - start_time
        logger.info(f"Response received in {elapsed_time:.2f} seconds")
        logger.debug(f"Response status: {response.status_code}")
        
        response.raise_for_status()
        result = response.json()
        
        translated_text = result.get('translated_text', '')
        logger.info(f"Translation successful")
        logger.info(f"Original ({source_lang}): {text}")
        logger.info(f"Translated ({target_lang}): {translated_text}")
        
        return translated_text
        
    except requests.exceptions.Timeout as e:
        elapsed_time = time.time() - start_time
        logger.error(f"Request timeout after {elapsed_time:.2f} seconds")
        logger.error(f"Error: {e}")
        return None
        
    except requests.exceptions.RequestException as e:
        elapsed_time = time.time() - start_time
        logger.error(f"Request failed after {elapsed_time:.2f} seconds")
        logger.error(f"Error: {e}")
        if hasattr(e, 'response') and e.response is not None:
            logger.error(f"Response status: {e.response.status_code}")
            logger.error(f"Response text: {e.response.text}")
        return None
        
    except Exception as e:
        elapsed_time = time.time() - start_time
        logger.error(f"Unexpected error after {elapsed_time:.2f} seconds")
        logger.error(f"Error type: {type(e).__name__}")
        logger.error(f"Error: {e}", exc_info=True)
        return None


# Example translations
if __name__ == "__main__":
    logger.info("=" * 60)
    logger.info("NLLB Translation Examples")
    logger.info("=" * 60)
    
    # Example 1: English to Urdu
    logger.info("\nExample 1: English to Urdu")
    translate_text(
        "Hello, how are you?",
        "eng_Latn",
        "urd_Arab"
    )
    
    # Example 2: Urdu to English
    logger.info("\nExample 2: Urdu to English")
    translate_text(
        "آپ کیسے ہیں؟",
        "urd_Arab",
        "eng_Latn"
    )
    
    # Example 3: English to Spanish
    logger.info("\nExample 3: English to Spanish")
    translate_text(
        "Good morning!",
        "eng_Latn",
        "spa_Latn"
    )
    
    # Example 4: English to Arabic
    logger.info("\nExample 4: English to Arabic")
    translate_text(
        "Thank you very much",
        "eng_Latn",
        "arb_Arab"
    )
    
    logger.info("=" * 60)
    logger.info("All examples completed")
    logger.info("=" * 60)


import requests
import json
import logging
import time
from typing import Optional
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger(__name__)

class NLLBTranslator:
    """Client for NLLB Translation API on RunPod"""
    
    def __init__(self, base_url: str, log_level: int = logging.INFO):
        """
        Initialize translator client
        
        Args:
            base_url: RunPod serverless endpoint URL
                     Example: https://api.runpod.ai/v2/jhnnjdmrjbdvjy/run
            log_level: Logging level (default: logging.INFO)
        """
        logger.setLevel(log_level)
        self.base_url = base_url.rstrip('/')
        # If it's a RunPod endpoint, we might need to adjust the path
        # Try direct FastAPI endpoints first
        self.translate_url = f"{self.base_url}/translate"
        self.health_url = f"{self.base_url}/health"
        self.languages_url = f"{self.base_url}/languages"
        
        logger.info(f"Initializing NLLB Translator client")
        logger.info(f"Base URL: {self.base_url}")
        logger.debug(f"Translate URL: {self.translate_url}")
        logger.debug(f"Health URL: {self.health_url}")
        logger.debug(f"Languages URL: {self.languages_url}")
    
    def translate(
        self,
        text: str,
        source_lang: str,
        target_lang: str,
        max_length: Optional[int] = 512
    ) -> dict:
        """
        Translate text from source language to target language
        
        Args:
            text: Text to translate
            source_lang: Source language code (e.g., 'eng_Latn', 'urd_Arab')
            target_lang: Target language code (e.g., 'eng_Latn', 'urd_Arab')
            max_length: Maximum length of translation (default: 512)
        
        Returns:
            Dictionary with translated_text, source_lang, target_lang
        """
        start_time = time.time()
        payload = {
            "text": text,
            "source_lang": source_lang,
            "target_lang": target_lang,
            "max_length": max_length
        }
        
        logger.info(f"Starting translation request")
        logger.info(f"Source language: {source_lang}")
        logger.info(f"Target language: {target_lang}")
        logger.info(f"Text length: {len(text)} characters")
        logger.debug(f"Text preview: {text[:50]}{'...' if len(text) > 50 else ''}")
        logger.debug(f"Max length: {max_length}")
        logger.debug(f"Request URL: {self.translate_url}")
        logger.debug(f"Request payload: {json.dumps(payload, ensure_ascii=False)}")
        
        try:
            logger.debug("Sending POST request to translation endpoint")
            response = requests.post(
                self.translate_url,
                json=payload,
                headers={"Content-Type": "application/json"},
                timeout=120  # Translation can take time
            )
            
            elapsed_time = time.time() - start_time
            logger.info(f"Response received in {elapsed_time:.2f} seconds")
            logger.debug(f"Response status code: {response.status_code}")
            logger.debug(f"Response headers: {dict(response.headers)}")
            
            response.raise_for_status()
            
            result = response.json()
            translated_text = result.get('translated_text', '')
            
            logger.info(f"Translation successful")
            logger.info(f"Translated text length: {len(translated_text)} characters")
            logger.debug(f"Translated text preview: {translated_text[:50]}{'...' if len(translated_text) > 50 else ''}")
            logger.debug(f"Full response: {json.dumps(result, ensure_ascii=False)}")
            
            return result
            
        except requests.exceptions.Timeout as e:
            elapsed_time = time.time() - start_time
            logger.error(f"Request timeout after {elapsed_time:.2f} seconds")
            logger.error(f"Timeout error: {str(e)}")
            raise
            
        except requests.exceptions.ConnectionError as e:
            elapsed_time = time.time() - start_time
            logger.error(f"Connection error after {elapsed_time:.2f} seconds")
            logger.error(f"Connection error: {str(e)}")
            logger.error(f"Failed to connect to: {self.translate_url}")
            raise
            
        except requests.exceptions.HTTPError as e:
            elapsed_time = time.time() - start_time
            logger.error(f"HTTP error after {elapsed_time:.2f} seconds")
            logger.error(f"HTTP status code: {e.response.status_code if hasattr(e, 'response') else 'N/A'}")
            if hasattr(e, 'response') and e.response is not None:
                logger.error(f"Response text: {e.response.text}")
                logger.error(f"Response headers: {dict(e.response.headers)}")
            logger.error(f"HTTP error: {str(e)}")
            raise
            
        except requests.exceptions.RequestException as e:
            elapsed_time = time.time() - start_time
            logger.error(f"Request failed after {elapsed_time:.2f} seconds")
            logger.error(f"Request error: {str(e)}")
            if hasattr(e, 'response') and e.response is not None:
                logger.error(f"Response status: {e.response.status_code}")
                logger.error(f"Response text: {e.response.text}")
            raise
            
        except Exception as e:
            elapsed_time = time.time() - start_time
            logger.error(f"Unexpected error after {elapsed_time:.2f} seconds")
            logger.error(f"Error type: {type(e).__name__}")
            logger.error(f"Error message: {str(e)}", exc_info=True)
            raise
    
    def get_supported_languages(self) -> dict:
        """Get list of all supported language codes"""
        start_time = time.time()
        logger.info("Fetching supported languages")
        logger.debug(f"Request URL: {self.languages_url}")
        
        try:
            logger.debug("Sending GET request to languages endpoint")
            response = requests.get(self.languages_url, timeout=30)
            
            elapsed_time = time.time() - start_time
            logger.info(f"Response received in {elapsed_time:.2f} seconds")
            logger.debug(f"Response status code: {response.status_code}")
            
            response.raise_for_status()
            
            result = response.json()
            total_languages = result.get('total_languages', 0)
            
            logger.info(f"Successfully fetched {total_languages} supported languages")
            logger.debug(f"Languages endpoint response: {json.dumps(result, ensure_ascii=False)}")
            
            return result
            
        except requests.exceptions.Timeout as e:
            elapsed_time = time.time() - start_time
            logger.error(f"Request timeout after {elapsed_time:.2f} seconds")
            logger.error(f"Timeout error: {str(e)}")
            raise
            
        except requests.exceptions.ConnectionError as e:
            elapsed_time = time.time() - start_time
            logger.error(f"Connection error after {elapsed_time:.2f} seconds")
            logger.error(f"Connection error: {str(e)}")
            logger.error(f"Failed to connect to: {self.languages_url}")
            raise
            
        except requests.exceptions.HTTPError as e:
            elapsed_time = time.time() - start_time
            logger.error(f"HTTP error after {elapsed_time:.2f} seconds")
            logger.error(f"HTTP status code: {e.response.status_code if hasattr(e, 'response') else 'N/A'}")
            if hasattr(e, 'response') and e.response is not None:
                logger.error(f"Response text: {e.response.text}")
            logger.error(f"HTTP error: {str(e)}")
            raise
            
        except requests.exceptions.RequestException as e:
            elapsed_time = time.time() - start_time
            logger.error(f"Request failed after {elapsed_time:.2f} seconds")
            logger.error(f"Request error: {str(e)}")
            if hasattr(e, 'response') and e.response is not None:
                logger.error(f"Response status: {e.response.status_code}")
                logger.error(f"Response text: {e.response.text}")
            raise
            
        except Exception as e:
            elapsed_time = time.time() - start_time
            logger.error(f"Unexpected error after {elapsed_time:.2f} seconds")
            logger.error(f"Error type: {type(e).__name__}")
            logger.error(f"Error message: {str(e)}", exc_info=True)
            raise
    
    def health_check(self) -> dict:
        """Check if the API is healthy"""
        start_time = time.time()
        logger.info("Performing health check")
        logger.debug(f"Request URL: {self.health_url}")
        
        try:
            logger.debug("Sending GET request to health endpoint")
            response = requests.get(self.health_url, timeout=10)
            
            elapsed_time = time.time() - start_time
            logger.info(f"Health check response received in {elapsed_time:.2f} seconds")
            logger.debug(f"Response status code: {response.status_code}")
            
            response.raise_for_status()
            
            result = response.json()
            status = result.get('status', 'unknown')
            model_loaded = result.get('model_loaded', False)
            
            if status == 'healthy' and model_loaded:
                logger.info("Health check passed - API is healthy and model is loaded")
            elif status == 'healthy':
                logger.warning("Health check passed but model may not be loaded")
            else:
                logger.warning(f"Health check returned status: {status}")
            
            logger.debug(f"Health check response: {json.dumps(result, ensure_ascii=False)}")
            
            return result
            
        except requests.exceptions.Timeout as e:
            elapsed_time = time.time() - start_time
            logger.error(f"Health check timeout after {elapsed_time:.2f} seconds")
            logger.error(f"Timeout error: {str(e)}")
            raise
            
        except requests.exceptions.ConnectionError as e:
            elapsed_time = time.time() - start_time
            logger.error(f"Health check connection error after {elapsed_time:.2f} seconds")
            logger.error(f"Connection error: {str(e)}")
            logger.error(f"Failed to connect to: {self.health_url}")
            raise
            
        except requests.exceptions.HTTPError as e:
            elapsed_time = time.time() - start_time
            logger.error(f"Health check HTTP error after {elapsed_time:.2f} seconds")
            logger.error(f"HTTP status code: {e.response.status_code if hasattr(e, 'response') else 'N/A'}")
            if hasattr(e, 'response') and e.response is not None:
                logger.error(f"Response text: {e.response.text}")
            logger.error(f"HTTP error: {str(e)}")
            raise
            
        except requests.exceptions.RequestException as e:
            elapsed_time = time.time() - start_time
            logger.error(f"Health check failed after {elapsed_time:.2f} seconds")
            logger.error(f"Request error: {str(e)}")
            if hasattr(e, 'response') and e.response is not None:
                logger.error(f"Response status: {e.response.status_code}")
                logger.error(f"Response text: {e.response.text}")
            raise
            
        except Exception as e:
            elapsed_time = time.time() - start_time
            logger.error(f"Unexpected error during health check after {elapsed_time:.2f} seconds")
            logger.error(f"Error type: {type(e).__name__}")
            logger.error(f"Error message: {str(e)}", exc_info=True)
            raise


# Example usage
if __name__ == "__main__":
    # Initialize with your RunPod endpoint
    # Set log_level=logging.DEBUG for more detailed logs
    translator = NLLBTranslator(
        "https://api.runpod.ai/v2/jhnnjdmrjbdvjy/run",
        log_level=logging.INFO
    )
    
    # Check health
    logger.info("=" * 50)
    logger.info("Starting example usage")
    logger.info("=" * 50)
    
    try:
        health = translator.health_check()
        logger.info(f"Health check result: {health}")
    except Exception as e:
        logger.error(f"Health check failed: {e}")
    
    # Translate example
    try:
        result = translator.translate(
            text="Hello, how are you?",
            source_lang="eng_Latn",
            target_lang="urd_Arab"
        )
        logger.info(f"Translation result: {result['translated_text']}")
        logger.info(f"Source: {result['source_lang']} -> Target: {result['target_lang']}")
    except Exception as e:
        logger.error(f"Translation failed: {e}")
    
    # Get supported languages
    try:
        languages = translator.get_supported_languages()
        logger.info(f"Total supported languages: {languages['total_languages']}")
    except Exception as e:
        logger.error(f"Failed to fetch languages: {e}")
    
    logger.info("=" * 50)
    logger.info("Example usage completed")
    logger.info("=" * 50)


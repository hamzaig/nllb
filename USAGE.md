# RunPod Serverless Usage Guide

Aap ne RunPod serverless par API deploy ki hai. Yeh guide aap ko batayegi ke is URL ko kaise use karein:

**Your RunPod Endpoint:** `https://api.runpod.ai/v2/jhnnjdmrjbdvjy/run`

## Method 1: Python Client Script

### Simple Usage:

```python
import requests

url = "https://api.runpod.ai/v2/jhnnjdmrjbdvjy/run/translate"

payload = {
    "text": "Hello, how are you?",
    "source_lang": "eng_Latn",
    "target_lang": "urd_Arab",
    "max_length": 512
}

response = requests.post(url, json=payload)
result = response.json()
print(result['translated_text'])
```

### Using the Client Class:

```python
from client import NLLBTranslator

translator = NLLBTranslator("https://api.runpod.ai/v2/jhnnjdmrjbdvjy/run")

# Translate
result = translator.translate(
    text="Hello, how are you?",
    source_lang="eng_Latn",
    target_lang="urd_Arab"
)
print(result['translated_text'])
```

## Method 2: cURL Command

```bash
curl -X POST "https://api.runpod.ai/v2/jhnnjdmrjbdvjy/run/translate" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Hello, how are you?",
    "source_lang": "eng_Latn",
    "target_lang": "urd_Arab",
    "max_length": 512
  }'
```

## Method 3: JavaScript/Fetch

```javascript
const response = await fetch('https://api.runpod.ai/v2/jhnnjdmrjbdvjy/run/translate', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    text: 'Hello, how are you?',
    source_lang: 'eng_Latn',
    target_lang: 'urd_Arab',
    max_length: 512
  })
});

const result = await response.json();
console.log(result.translated_text);
```

## Common Language Codes

- **English**: `eng_Latn`
- **Urdu**: `urd_Arab`
- **Hindi**: `hin_Deva`
- **Arabic**: `arb_Arab`
- **Spanish**: `spa_Latn`
- **French**: `fra_Latn`
- **German**: `deu_Latn`
- **Chinese (Simplified)**: `zho_Hans`
- **Punjabi**: `pan_Guru`
- **Pashto**: `pbt_Arab`

## API Endpoints

### Translate
- **URL**: `{your_endpoint}/translate`
- **Method**: POST
- **Body**:
```json
{
  "text": "Text to translate",
  "source_lang": "eng_Latn",
  "target_lang": "urd_Arab",
  "max_length": 512
}
```

### Health Check
- **URL**: `{your_endpoint}/health`
- **Method**: GET

### Get Languages
- **URL**: `{your_endpoint}/languages`
- **Method**: GET

## Response Format

```json
{
  "translated_text": "ترجمہ شدہ متن",
  "source_lang": "eng_Latn",
  "target_lang": "urd_Arab"
}
```

## Error Handling

Agar error aaye to response mein detail milegi:

```json
{
  "detail": "Error message here"
}
```

## Notes

1. Pehli request thodi der le sakti hai kyunke model load ho raha hoga
2. Translation quality ke liye proper language codes use karein
3. Long text ke liye `max_length` adjust kar sakte hain (max 1024)


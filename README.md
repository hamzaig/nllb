# NLLB-200 Translation API

FastAPI service for the NLLB-200-3.3B multilingual translation model from Meta AI.

## Features

- Translation between 200 languages
- RESTful API with FastAPI
- Docker support
- Health check endpoint
- Language code listing

## Running with Docker

Build the Docker image:
```bash
docker build -t nllb-api .
```

Run the container:
```bash
docker run -p 8000:8000 nllb-api
```

The API will be available at `http://localhost:8000`

## API Endpoints

- `GET /` - Root endpoint with API information
- `GET /health` - Health check endpoint
- `POST /translate` - Translate text between languages
- `GET /languages` - List all supported language codes

## Translation Request Format

Send a POST request to `/translate` with JSON body:
- `text`: Text to translate
- `source_lang`: Source language code (e.g., 'eng_Latn')
- `target_lang`: Target language code (e.g., 'spa_Latn')
- `max_length`: Optional, maximum translation length (default: 512)

## Language Codes

Language codes follow the format: `{language}_{script}` (e.g., `eng_Latn`, `arb_Arab`)

Common examples:
- English: `eng_Latn`
- Spanish: `spa_Latn`
- French: `fra_Latn`
- Arabic: `arb_Arab`
- Chinese (Simplified): `zho_Hans`
- Hindi: `hin_Deva`

Use the `/languages` endpoint to get the complete list of supported languages.

## Model Information

This API uses the NLLB-200-3.3B model from Meta AI, which supports translation between 200 languages. The model is loaded automatically when the service starts.

## License

The NLLB-200 model is licensed under CC-BY-NC-4.0.

# nllb

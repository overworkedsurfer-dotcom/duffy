# English to Spanish Translator

A lightweight Docker container for translating English to Spanish using the Helsinki-NLP OPUS-MT model.

## Features

- Small footprint (~300MB model)
- Fast translations
- Simple web interface
- Runs completely locally (no API keys needed)
- Easy one-command startup

## Quick Start

### Build and Run

```bash
docker-compose up --build
```

Then open your browser to: **http://localhost:5000**

### Stop the Container

```bash
docker-compose down
```

## Usage

### Web Interface

1. Start the container with `docker-compose up`
2. Open http://localhost:5000 in your browser
3. Type or paste English text in the left box
4. Click "Translate" or press Enter
5. See the Spanish translation in the right box

### API Usage

You can also use the translation API directly:

```bash
curl -X POST http://localhost:5000/translate \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello, how are you?"}'
```

Response:
```json
{
  "translation": "Hola, ¿cómo estás?"
}
```

## Requirements

- Docker
- Docker Compose

## Model Information

This translator uses the **Helsinki-NLP/opus-mt-en-es** model from Hugging Face:
- Model size: ~300MB
- Architecture: MarianMT
- Quality: Good for general purpose translation
- Speed: Fast on CPU

## Customization

To change the port, edit `docker-compose.yml`:

```yaml
ports:
  - "8080:5000"  # Use port 8080 instead
```

## License

MIT
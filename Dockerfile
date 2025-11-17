FROM python:3.11-slim

WORKDIR /app

# Install dependencies
RUN pip install --no-cache-dir transformers torch flask sentencepiece protobuf

# Copy application files
COPY translator.py .
COPY templates templates/

# Download model at build time to avoid downloading on each run
RUN python -c "from transformers import MarianMTModel, MarianTokenizer; model_name = 'Helsinki-NLP/opus-mt-en-es'; MarianTokenizer.from_pretrained(model_name); MarianMTModel.from_pretrained(model_name)"

EXPOSE 5000

CMD ["python", "translator.py"]

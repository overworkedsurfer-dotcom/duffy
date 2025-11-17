from flask import Flask, request, render_template, jsonify
from transformers import MarianMTModel, MarianTokenizer

app = Flask(__name__)

# Load model and tokenizer
model_name = "Helsinki-NLP/opus-mt-en-es"
print("Loading model...")
tokenizer = MarianTokenizer.from_pretrained(model_name)
model = MarianMTModel.from_pretrained(model_name)
print("Model loaded successfully!")

def translate(text):
    """Translate English text to Spanish"""
    tokens = tokenizer([text], return_tensors="pt", padding=True)
    translated = model.generate(**tokens)
    return tokenizer.decode(translated[0], skip_special_tokens=True)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/translate', methods=['POST'])
def translate_text():
    data = request.get_json()
    text = data.get('text', '')

    if not text:
        return jsonify({'error': 'No text provided'}), 400

    translation = translate(text)
    return jsonify({'translation': translation})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)

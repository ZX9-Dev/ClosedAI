from flask import Flask, request, jsonify
from transformers import BlenderbotTokenizer, BlenderbotForConditionalGeneration
from flask_cors import CORS
import torch

app = Flask(__name__, static_folder='public', static_url_path='/')
CORS(app)

model_name = 'facebook/blenderbot-400M-distill'
tokenizer = BlenderbotTokenizer.from_pretrained(model_name)
model = BlenderbotForConditionalGeneration.from_pretrained(model_name)

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.get_json()
    prompt = data.get('prompt')

    if not prompt:
        return jsonify({'error': 'No prompt provided!'}), 400

    inputs = tokenizer([prompt], return_tensors='pt')
    reply_ids = model.generate(**inputs, max_new_tokens=100)
    reply = tokenizer.decode(reply_ids[0], skip_special_tokens=True)

    return jsonify({'response': reply})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
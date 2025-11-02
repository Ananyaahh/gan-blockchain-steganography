from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import os
from werkzeug.utils import secure_filename
from config import UPLOAD_FOLDER, FLASK_PORT, FLASK_HOST, allowed_file
from models.blockchain import Blockchain
from utils.encoder import MessageEncoder
from utils.decoder import MessageDecoder

app = Flask(__name__)
CORS(app)

blockchain = Blockchain()
encoder = MessageEncoder(blockchain)
decoder = MessageDecoder(blockchain)

@app.route('/')
def index():
    return jsonify({
        'status': 'running',
        'message': 'GAN Image Steganography API'
    })

@app.route('/api/encode', methods=['POST'])
def encode_message():
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No image provided'}), 400
        
        if 'message' not in request.form:
            return jsonify({'error': 'No message provided'}), 400
        
        image_file = request.files['image']
        message = request.form['message']
        
        if image_file.filename == '':
            return jsonify({'error': 'No image selected'}), 400
        
        if not allowed_file(image_file.filename):
            return jsonify({'error': 'Invalid file type'}), 400
        
        image_bytes = image_file.read()
        result = encoder.encode(image_bytes, message)
        
        filename = secure_filename(image_file.filename)
        output_filename = f"encoded_{filename}"
        output_path = os.path.join(UPLOAD_FOLDER, output_filename)
        
        with open(output_path, 'wb') as f:
            f.write(result['encoded_image'])
        
        return jsonify({
            'success': True,
            'message': 'Message encoded successfully',
            'image_hash': result['image_hash'],
            'block_index': result['block']['index'],
            'download_url': f'/api/download/{output_filename}'
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/decode', methods=['POST'])
def decode_message():
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No image provided'}), 400
        
        image_file = request.files['image']
        
        if image_file.filename == '':
            return jsonify({'error': 'No image selected'}), 400
        
        if not allowed_file(image_file.filename):
            return jsonify({'error': 'Invalid file type'}), 400
        
        image_bytes = image_file.read()
        result = decoder.decode(image_bytes)
        
        return jsonify({
            'success': True,
            'message': result['message'],
            'image_hash': result['image_hash'],
            'verified': result['verified'],
            'block': result['block']
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/download/<filename>')
def download_file(filename):
    try:
        file_path = os.path.join(UPLOAD_FOLDER, filename)
        if not os.path.exists(file_path):
            return jsonify({'error': 'File not found'}), 404
        return send_file(file_path, as_attachment=True)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/blockchain')
def get_blockchain():
    return jsonify({
        'chain': blockchain.get_chain(),
        'length': len(blockchain.chain)
    })

if __name__ == '__main__':
    print("=" * 60)
    print("🚀 GAN Image Steganography Server")
    print("=" * 60)
    print(f"📍 Server: http://localhost:{FLASK_PORT}")
    print(f"📁 Upload folder: {UPLOAD_FOLDER}")
    print("=" * 60)
    app.run(host=FLASK_HOST, port=FLASK_PORT, debug=True)
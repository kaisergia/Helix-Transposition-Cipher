from flask import Flask, request, jsonify, render_template
from spiral import encrypt_spiral, decrypt_spiral, create_spiral_path
import math
import os

app = Flask(__name__)

# Ensure the templates directory exists
templates_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'templates')
os.makedirs(templates_dir, exist_ok=True)

def create_grid(text, size):
    """Create a grid from text."""
    grid = []
    for i in range(size):
        row = list(text[i * size:(i + 1) * size])
        grid.append(row)
    return grid

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/encrypt', methods=['POST'])
def encrypt():
    try:
        data = request.json
        message = data['message']
        key = data['key']
        
        # Remove spaces and convert to uppercase
        text = message.replace(" ", "").upper()
        
        # Calculate grid size
        size = math.ceil(math.sqrt(len(text)))
        
        # Pad with X if needed
        padding = size * size - len(text)
        text += 'X' * padding
        
        # Create input grid
        input_grid = create_grid(text, size)
        
        # Get encryption path
        start_corner = key // 10
        direction = key % 10
        clockwise = (direction == 1)
        path = create_spiral_path(size, start_corner, clockwise)
        
        # Encrypt
        ciphertext = encrypt_spiral(message, key)
        
        # Create output grid
        output_grid = create_grid(ciphertext, size)
        
        return jsonify({
            'operation': 'Encrypted',
            'result': ciphertext,
            'input_grid': input_grid,
            'output_grid': output_grid,
            'path': path
        })
    except Exception as e:
        return jsonify({
            'error': str(e)
        }), 400

@app.route('/decrypt', methods=['POST'])
def decrypt():
    try:
        data = request.json
        message = data['message']
        key = data['key']
        
        # Calculate grid size
        size = math.ceil(math.sqrt(len(message)))
        
        # Get decryption path
        start_corner = key // 10
        direction = key % 10
        clockwise = (direction == 1)
        path = create_spiral_path(size, start_corner, clockwise)
        
        # Create input grid
        input_grid = create_grid(message.upper(), size)
        
        # Decrypt
        plaintext = decrypt_spiral(message, key)
        
        # Create output grid (row by row)
        text = plaintext + 'X' * (size * size - len(plaintext))
        output_grid = create_grid(text, size)
        
        return jsonify({
            'operation': 'Decrypted',
            'result': plaintext,
            'input_grid': input_grid,
            'output_grid': output_grid,
            'path': path
        })
    except Exception as e:
        return jsonify({
            'error': str(e)
        }), 400

if __name__ == '__main__':
    # Only use debug mode when running locally
    debug_mode = os.environ.get('FLASK_ENV') == 'development'
    app.run(debug=debug_mode, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
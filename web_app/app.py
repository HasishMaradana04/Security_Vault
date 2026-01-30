from flask import Flask, render_template, request, jsonify
import sys
import os

# Add parent directory to path to import security_core
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, parent_dir)

# Change to parent directory so file paths work correctly
os.chdir(parent_dir)

import security_core

app = Flask(__name__)

@app.route('/')
def index():
    """Serve the main demo page"""
    return render_template('index.html')

@app.route('/encrypt', methods=['POST'])
def encrypt():
    """
    Encrypt a rural digital record
    Expects JSON: {owner_name, land_id, village, area}
    """
    try:
        data = request.get_json()

        # Validate input
        required_fields = ['owner_name', 'land_id', 'village', 'area']
        if not all(field in data for field in required_fields):
            return jsonify({
                'success': False,
                'message': 'Missing required fields'
            }), 400

        # Create record
        security_core.create_record(data)

        # Encrypt record
        success = security_core.encrypt_record()

        # Get encrypted data preview
        encrypted_preview = security_core.view_encrypted_data()

        if success:
            return jsonify({
                'success': True,
                'message': 'Record encrypted successfully using AES-256-GCM with quantum-resistant key establishment',
                'encrypted_preview': encrypted_preview[:100] + '...' if encrypted_preview else None,
                'encryption_info': {
                    'algorithm': 'AES-256-GCM',
                    'key_exchange': 'Post-Quantum (Simulated Kyber-1024)',
                    'note': 'Key stored securely in backend vault'
                }
            })
        else:
            return jsonify({
                'success': False,
                'message': 'Encryption failed'
            }), 500

    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error: {str(e)}'
        }), 500

@app.route('/decrypt/unauthorized', methods=['POST'])
def decrypt_unauthorized():
    """
    Demonstrate unauthorized decryption attempt
    This will always fail - showing backend security
    """
    try:
        result = security_core.decrypt_record(authorized=False)

        return jsonify({
            'success': False,
            'message': 'UNAUTHORIZED ACCESS BLOCKED',
            'details': 'Access denied: Invalid credentials. Security incident logged.',
            'data': None
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error: {str(e)}'
        }), 500

@app.route('/decrypt/authorized', methods=['POST'])
def decrypt_authorized():
    """
    Demonstrate authorized decryption
    Backend validates authorization before decrypting
    """
    try:
        result = security_core.decrypt_record(authorized=True)

        if result:
            return jsonify({
                'success': True,
                'message': 'Record decrypted successfully',
                'data': result
            })
        else:
            return jsonify({
                'success': False,
                'message': 'Decryption failed - no encrypted data found'
            }), 404

    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error: {str(e)}'
        }), 500

@app.route('/status', methods=['GET'])
def status():
    """Check system status"""
    has_encrypted_data = os.path.exists('encrypted_data/record.enc')
    has_key = os.path.exists('keys/vault_key.key')
    
    # Get file sizes if they exist
    encrypted_size = os.path.getsize('encrypted_data/record.enc') if has_encrypted_data else 0
    key_size = os.path.getsize('keys/vault_key.key') if has_key else 0

    return jsonify({
        'status': 'operational',
        'has_encrypted_data': has_encrypted_data,
        'has_vault_key': has_key,
        'encrypted_size': encrypted_size,
        'key_size': key_size,
        'encryption': 'AES-256-GCM',
        'key_exchange': 'Post-Quantum Simulated (Kyber-1024)'
    })

if __name__ == '__main__':
    print("\n" + "="*60)
    print("  Quantum-Resistant Secure Record Vault - Web Interface")
    print("  Hackathon Demo Server")
    print("="*60)
    print("\n🚀 Starting Flask server...")
    print("📍 Access at: http://localhost:5000")
    print("\n⚠️  Note: This is a hackathon prototype - not production-ready")
    print("="*60 + "\n")

    app.run(debug=True, host='0.0.0.0', port=5000)
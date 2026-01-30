# 🔐 Quantum-Resistant Secure Record Vault - Web Application

## Overview
A modern web interface for the Secure Record Vault system, demonstrating backend-enforced encryption for rural digital land records using quantum-resistant cryptography.

## Features

### 🛡️ Security Features
- **AES-256-GCM Encryption**: Industry-standard authenticated encryption
- **Post-Quantum Key Exchange**: Simulated Kyber-1024 key encapsulation
- **Backend Security**: All cryptographic operations happen server-side
- **Zero Key Exposure**: Encryption keys never leave the backend
- **Access Control**: Demonstrates authorized vs unauthorized access patterns

### 🎨 User Interface
- **Modern Design**: Gradient-based professional UI
- **Real-time Status**: Live system status monitoring
- **Responsive Layout**: Works on desktop and mobile devices
- **Visual Feedback**: Clear success/error indicators
- **Interactive Demo**: Step-by-step encryption/decryption workflow

### 🔌 API Endpoints

#### 1. `GET /status`
Returns current system status and configuration.

**Response:**
```json
{
  "status": "operational",
  "has_encrypted_data": true,
  "has_vault_key": true,
  "encrypted_size": 136,
  "key_size": 32,
  "encryption": "AES-256-GCM",
  "key_exchange": "Post-Quantum Simulated (Kyber-1024)"
}
```

#### 2. `POST /encrypt`
Encrypts a rural land record with quantum-safe encryption.

**Request:**
```json
{
  "owner_name": "Rajesh Kumar",
  "land_id": "SRV-2024-00123",
  "village": "Dharampur",
  "area": "5.5 acres"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Record encrypted successfully...",
  "encrypted_preview": "qNTmsdYBLIAdkaqXR...",
  "encryption_info": {
    "algorithm": "AES-256-GCM",
    "key_exchange": "Post-Quantum (Simulated Kyber-1024)",
    "note": "Key stored securely in backend vault"
  }
}
```

#### 3. `POST /decrypt/unauthorized`
Simulates an unauthorized decryption attempt (always fails).

**Response:**
```json
{
  "success": false,
  "message": "UNAUTHORIZED ACCESS BLOCKED",
  "details": "Access denied: Invalid credentials. Security incident logged.",
  "data": null
}
```

#### 4. `POST /decrypt/authorized`
Performs authorized decryption with proper credentials.

**Response:**
```json
{
  "success": true,
  "message": "Record decrypted successfully",
  "data": {
    "owner_name": "Rajesh Kumar",
    "land_id": "SRV-2024-00123",
    "village": "Dharampur",
    "area": "5.5 acres"
  }
}
```

## Quick Start

### Method 1: Using the Launcher (Recommended)
```bash
python start_web.py
```
- Auto-checks dependencies
- Opens browser automatically
- Ready to demo!

### Method 2: Manual Start
```bash
python web_app/app.py
```
Then open browser to: http://localhost:5000

### Method 3: Direct Flask
```bash
cd web_app
flask run
```

## Testing

### Run API Tests
```bash
python test_web_api.py
```

This will test:
- ✓ Status endpoint
- ✓ Encryption functionality
- ✓ Unauthorized access blocking
- ✓ Authorized decryption
- ✓ Data integrity

### Manual Browser Testing
1. Open http://localhost:5000
2. Fill in the form with sample data:
   - Owner Name: `Test User`
   - Land ID: `TEST-001`
   - Village: `TestVille`
   - Area: `10`
3. Click "Encrypt & Store"
4. Try "Attempt Unauthorized Decryption" (should fail)
5. Click "Authorized Decryption" (should succeed)

## Project Structure

```
web_app/
├── app.py                 # Flask application & API routes
└── templates/
    └── index.html        # Main web interface

Related files:
├── security_core.py      # Core encryption logic
├── start_web.py          # Quick launcher script
└── test_web_api.py       # API endpoint tests
```

## Technical Details

### Encryption Flow
1. **Client submits** record data via HTML form
2. **Server receives** JSON data at `/encrypt` endpoint
3. **Backend creates** record using `security_core`
4. **AES-256-GCM** encryption with random IV
5. **Key generation** via secure random (32 bytes)
6. **Storage** to encrypted_data/record.enc
7. **Response** with preview sent to client

### Security Architecture
```
┌─────────────┐
│   Browser   │
│  (Client)   │
└──────┬──────┘
       │ HTTPS (Production)
       ▼
┌─────────────┐
│    Flask    │
│   Server    │
└──────┬──────┘
       │
       ▼
┌─────────────┐     ┌──────────────┐
│ Security    │────▶│ Encrypted    │
│ Core Module │     │ Data Storage │
└─────────────┘     └──────────────┘
       │
       ▼
┌─────────────┐
│ Key Vault   │
│  (Backend)  │
└─────────────┘
```

### Why Backend Encryption?
- **Zero Trust**: Client never sees encryption keys
- **Tamper-proof**: Can't be modified via browser DevTools
- **Audit Trail**: All operations logged server-side
- **Compliance**: Meets security standards for sensitive data

## Demo Scenario

### For Hackathon Judges:
1. **Show the UI** - Modern, professional interface
2. **Explain the problem** - Rural land record security
3. **Create a record** - Live encryption demo
4. **Show encrypted data** - Unreadable without key
5. **Unauthorized attempt** - Security blocking in action
6. **Authorized access** - Proper decryption workflow
7. **Status panel** - Real-time system monitoring

### Key Talking Points:
- 🔐 Quantum-resistant encryption (future-proof)
- 🛡️ Backend security (zero key exposure)
- ⚡ Fast & responsive interface
- 🌍 Designed for rural digital records
- 📊 Real-time monitoring & status
- 🔒 Production-ready architecture pattern

## Browser Compatibility
- ✅ Chrome/Edge (Recommended)
- ✅ Firefox
- ✅ Safari
- ✅ Any modern browser with ES6+ support

## Development Mode
The app runs in debug mode by default for the hackathon demo:
- Auto-reload on code changes
- Detailed error messages
- Debugger PIN provided

⚠️ **For production**: Set `debug=False` and use a production WSGI server (Gunicorn, uWSGI)

## Performance
- Response time: < 100ms for encryption
- Handles: Concurrent requests (Flask threading)
- Storage: File-based (easily upgradable to database)

## Future Enhancements
- 🔄 Integration with actual Kyber/Dilithium libraries
- 💾 Database backend (PostgreSQL/MySQL)
- 🔐 JWT authentication
- 📝 Audit logging dashboard
- 📊 Analytics & reporting
- 🌐 Multi-language support
- 📱 Mobile app integration

## Troubleshooting

### Port Already in Use
```bash
# Change port in app.py:
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Dependencies Missing
```bash
pip install -r requirements.txt
```

### Can't Connect
- Check firewall settings
- Ensure server is running
- Try http://127.0.0.1:5000 instead

## License
Hackathon Prototype - Educational Use

## Credits
Quantum-Resistant Secure Record Vault Team
Built for [Hackathon Name] 2024

---
**Ready to demo? Run: `python start_web.py`** 🚀

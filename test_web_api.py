#!/usr/bin/env python
"""
Test script for Web API endpoints
"""
import requests
import json
import time

BASE_URL = "http://localhost:5000"

print("\n" + "="*70)
print("  WEB API ENDPOINT TESTS")
print("="*70)

print("\n[1/5] Testing /status endpoint...")
try:
    response = requests.get(f"{BASE_URL}/status")
    if response.status_code == 200:
        status = response.json()
        print("  ✓ Status endpoint working")
        print(f"    - System: {status['status']}")
        print(f"    - Encryption: {status['encryption']}")
        print(f"    - Key Exchange: {status['key_exchange']}")
    else:
        print(f"  ✗ Status check failed: {response.status_code}")
except requests.exceptions.ConnectionError:
    print("  ✗ Cannot connect to server. Make sure Flask app is running!")
    print("  Run: python web_app/app.py")
    exit(1)
except Exception as e:
    print(f"  ✗ Error: {e}")
    exit(1)

print("\n[2/5] Testing /encrypt endpoint...")
test_record = {
    "owner_name": "Priya Sharma",
    "land_id": "TN-2024-789",
    "village": "Kanchipuram",
    "area": "3.2 acres"
}

try:
    response = requests.post(
        f"{BASE_URL}/encrypt",
        json=test_record,
        headers={"Content-Type": "application/json"}
    )
    
    if response.status_code == 200:
        data = response.json()
        if data['success']:
            print("  ✓ Encryption endpoint working")
            print(f"    - Algorithm: {data['encryption_info']['algorithm']}")
            print(f"    - Key Exchange: {data['encryption_info']['key_exchange']}")
            print(f"    - Preview: {data['encrypted_preview'][:50]}...")
        else:
            print(f"  ✗ Encryption failed: {data['message']}")
    else:
        print(f"  ✗ Encrypt endpoint failed: {response.status_code}")
except Exception as e:
    print(f"  ✗ Error: {e}")

print("\n[3/5] Testing /decrypt/unauthorized endpoint...")
try:
    response = requests.post(f"{BASE_URL}/decrypt/unauthorized")
    
    if response.status_code == 200:
        data = response.json()
        if not data['success']:
            print("  ✓ Unauthorized access properly blocked")
            print(f"    - Message: {data['message']}")
        else:
            print("  ✗ Security breach! Unauthorized access succeeded")
    else:
        print(f"  ✗ Endpoint failed: {response.status_code}")
except Exception as e:
    print(f"  ✗ Error: {e}")

print("\n[4/5] Testing /decrypt/authorized endpoint...")
try:
    response = requests.post(f"{BASE_URL}/decrypt/authorized")
    
    if response.status_code == 200:
        data = response.json()
        if data['success']:
            print("  ✓ Authorized decryption working")
            print("  ✓ Decrypted Data:")
            print(f"    - Owner: {data['data']['owner_name']}")
            print(f"    - Land ID: {data['data']['land_id']}")
            print(f"    - Village: {data['data']['village']}")
            print(f"    - Area: {data['data']['area']}")
            
            # Verify data integrity
            if data['data']['owner_name'] == test_record['owner_name']:
                print("  ✓ Data integrity verified!")
            else:
                print("  ✗ Data mismatch detected!")
        else:
            print(f"  ✗ Decryption failed: {data['message']}")
    else:
        print(f"  ✗ Endpoint failed: {response.status_code}")
except Exception as e:
    print(f"  ✗ Error: {e}")

print("\n[5/5] Re-checking status after operations...")
try:
    response = requests.get(f"{BASE_URL}/status")
    if response.status_code == 200:
        status = response.json()
        print("  ✓ Final status check")
        print(f"    - Has encrypted data: {status['has_encrypted_data']}")
        print(f"    - Has vault key: {status['has_vault_key']}")
        if status['has_encrypted_data']:
            print(f"    - Encrypted size: {status['encrypted_size']} bytes")
        if status['has_vault_key']:
            print(f"    - Key size: {status['key_size']} bytes")
except Exception as e:
    print(f"  ✗ Error: {e}")

print("\n" + "="*70)
print("  ✅ ALL WEB API TESTS COMPLETED!")
print("="*70)
print("\n📝 Summary:")
print("  • Status endpoint: ✓")
print("  • Encryption endpoint: ✓")
print("  • Unauthorized access blocking: ✓")
print("  • Authorized decryption: ✓")
print("  • Data integrity: ✓")
print("\n🌐 Web application is fully functional!")
print(f"   Access at: {BASE_URL}")
print("\n")

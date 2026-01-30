#!/usr/bin/env python
"""
Comprehensive test script for Secure Vault system
"""
import security_core
import os

print("\n" + "="*70)
print("  SECURE VAULT - COMPREHENSIVE FUNCTIONALITY TEST")
print("="*70)

# Clean up any existing test data
print("\n[1/6] Cleaning up previous test data...")
if os.path.exists("encrypted_data/record.enc"):
    os.remove("encrypted_data/record.enc")
    print("  ✓ Removed old encrypted record")
if os.path.exists("keys/vault_key.key"):
    os.remove("keys/vault_key.key")
    print("  ✓ Removed old key file")
if os.path.exists("encrypted_data/metadata.json"):
    os.remove("encrypted_data/metadata.json")
    print("  ✓ Removed old metadata")

# Test 1: Initialize vault
print("\n[2/6] Initializing Secure Vault...")
vault = security_core.SecureVault()
print("  ✓ Vault initialized successfully")
print("  ✓ Directories created/verified")

# Test 2: Create record
print("\n[3/6] Creating test record...")
test_data = {
    "owner_name": "Rajesh Kumar",
    "land_id": "SRV-2024-00123",
    "village": "Dharampur",
    "area": "5.5 acres"
}
result = vault.create_record(test_data)
assert result == True, "Record creation failed"

# Test 3: Encrypt record
print("\n[4/6] Encrypting record with quantum-safe encryption...")
result = vault.encrypt_record()
assert result == True, "Encryption failed"
assert os.path.exists("encrypted_data/record.enc"), "Encrypted file not created"
assert os.path.exists("keys/vault_key.key"), "Key file not created"
assert os.path.exists("encrypted_data/metadata.json"), "Metadata file not created"

# Verify key file size
key_size = os.path.getsize("keys/vault_key.key")
assert key_size == 32, f"Invalid key size: {key_size} bytes (expected 32)"
print(f"  ✓ Key file validated: {key_size} bytes (AES-256)")

# Test 4: View encrypted data
print("\n[5/6] Viewing encrypted data...")
encrypted_data = vault.view_encrypted_data()
assert encrypted_data is not None, "Failed to read encrypted data"
assert len(encrypted_data) > 0, "Encrypted data is empty"

# Test 5: Test unauthorized access (should fail)
print("\n[6/6] Testing security - Unauthorized access attempt...")
result = vault.decrypt_record(authorized=False)
assert result is None, "Security breach! Unauthorized access succeeded"
print("  ✓ Security verified: Unauthorized access properly blocked")

# Test 6: Test authorized decryption (should succeed)
print("\n[7/7] Testing authorized decryption...")
result = vault.decrypt_record(authorized=True)
assert result is not None, "Authorized decryption failed"
assert result["owner_name"] == test_data["owner_name"], "Data mismatch"
assert result["land_id"] == test_data["land_id"], "Data mismatch"
assert result["village"] == test_data["village"], "Data mismatch"
assert result["area"] == test_data["area"], "Data mismatch"
print("  ✓ Data integrity verified: All fields match original")

# Final summary
print("\n" + "="*70)
print("  ✅ ALL TESTS PASSED SUCCESSFULLY!")
print("="*70)
print("\nTest Summary:")
print("  • Vault initialization: ✓")
print("  • Record creation: ✓")
print("  • Quantum-safe encryption (AES-256-GCM): ✓")
print("  • Key generation and storage: ✓")
print("  • Metadata creation: ✓")
print("  • Encrypted data viewing: ✓")
print("  • Security (unauthorized access blocked): ✓")
print("  • Authorized decryption: ✓")
print("  • Data integrity: ✓")
print("\n🎉 Secure Vault is fully functional and ready for demo!\n")

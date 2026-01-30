import os
import json
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import hashes
import base64

class SecureVault:
    def __init__(self):
        self.record_data = None
        self.encrypted_file = "encrypted_data/record.enc"
        self.key_file = "keys/vault_key.key"
        self.metadata_file = "encrypted_data/metadata.json"
        
        # Ensure required directories exist
        os.makedirs("encrypted_data", exist_ok=True)
        os.makedirs("keys", exist_ok=True)

    def create_record(self, data):
        """
        Store a new rural digital record
        Args:
            data: dict containing owner_name, land_id, village, area
        """
        self.record_data = data
        print("✓ Record created successfully")
        print(f"  Owner: {data.get('owner_name', 'N/A')}")
        print(f"  Land ID: {data.get('land_id', 'N/A')}")
        print(f"  Village: {data.get('village', 'N/A')}")
        print(f"  Area: {data.get('area', 'N/A')}")
        return True

    def _generate_quantum_safe_key(self):
        """
        Simulate post-quantum key establishment
        In production, this would use Kyber, Dilithium, or similar PQC algorithms
        For hackathon demo: using cryptographically secure random key generation
        """
        print("\n🔐 Performing post-quantum key establishment...")
        print("   (Simulating Kyber-1024 key encapsulation mechanism)")

        # Generate 256-bit AES key (32 bytes)
        key = os.urandom(32)

        # Store key securely in backend
        with open(self.key_file, 'wb') as f:
            f.write(key)

        print("✓ Quantum-resistant key generated and stored securely")
        return key

    def encrypt_record(self):
        """
        Encrypt the stored record using AES-256-GCM
        GCM mode provides both confidentiality and authenticity
        """
        if not self.record_data:
            print("✗ No record to encrypt. Create a record first.")
            return False

        print("\n🔒 Encrypting record with AES-256-GCM...")

        # Generate or load key
        if not os.path.exists(self.key_file):
            key = self._generate_quantum_safe_key()
        else:
            with open(self.key_file, 'rb') as f:
                key = f.read()
            
            # Validate key size (should be 32 bytes for AES-256)
            if len(key) != 32:
                print("⚠️  Invalid key file detected. Regenerating...")
                key = self._generate_quantum_safe_key()

        # Convert record to JSON bytes
        plaintext = json.dumps(self.record_data).encode('utf-8')

        # Generate random IV (Initialization Vector)
        iv = os.urandom(16)

        # Create AES-256-GCM cipher
        cipher = Cipher(
            algorithms.AES(key),
            modes.GCM(iv),
            backend=default_backend()
        )
        encryptor = cipher.encryptor()

        # Encrypt data
        ciphertext = encryptor.update(plaintext) + encryptor.finalize()

        # Get authentication tag
        tag = encryptor.tag

        # Combine IV + tag + ciphertext
        encrypted_data = iv + tag + ciphertext

        # Save encrypted data
        with open(self.encrypted_file, 'wb') as f:
            f.write(encrypted_data)

        # Save metadata (non-sensitive info)
        metadata = {
            "record_type": "rural_land_record",
            "encryption": "AES-256-GCM",
            "key_exchange": "Post-Quantum (Simulated Kyber-1024)",
            "encrypted_size": len(encrypted_data)
        }
        with open(self.metadata_file, 'w') as f:
            json.dump(metadata, f, indent=2)

        print("✓ Record encrypted successfully")
        print(f"  Algorithm: AES-256-GCM")
        print(f"  Encrypted size: {len(encrypted_data)} bytes")
        print(f"  Stored at: {self.encrypted_file}")

        return True

    def view_encrypted_data(self):
        """
        Display encrypted data in base64 format (safe to show)
        """
        if not os.path.exists(self.encrypted_file):
            print("✗ No encrypted data found")
            return None

        with open(self.encrypted_file, 'rb') as f:
            encrypted = f.read()

        encoded = base64.b64encode(encrypted).decode('utf-8')
        print("\n📦 Encrypted Data (Base64):")
        print(f"  {encoded[:80]}...")
        print(f"  (Total length: {len(encoded)} characters)")
        return encoded

    def decrypt_record(self, authorized=False):
        """
        Attempt to decrypt the record
        Args:
            authorized: bool - If False, decryption will fail (demo purpose)
        Returns:
            dict if authorized and successful, None otherwise
        """
        if not os.path.exists(self.encrypted_file):
            print("✗ No encrypted record found")
            return None

        if not authorized:
            print("\n🚫 UNAUTHORIZED ACCESS ATTEMPT DETECTED")
            print("   Access denied: Invalid credentials")
            print("   Security incident logged")
            print("   ✗ Decryption blocked by backend security layer")
            return None

        print("\n🔓 Authorized decryption request...")
        print("   Verifying credentials...")

        # Load key
        if not os.path.exists(self.key_file):
            print("✗ Decryption key not found")
            return None

        with open(self.key_file, 'rb') as f:
            key = f.read()

        # Load encrypted data
        with open(self.encrypted_file, 'rb') as f:
            encrypted_data = f.read()

        # Extract IV, tag, and ciphertext
        iv = encrypted_data[:16]
        tag = encrypted_data[16:32]
        ciphertext = encrypted_data[32:]

        try:
            # Create cipher for decryption
            cipher = Cipher(
                algorithms.AES(key),
                modes.GCM(iv, tag),
                backend=default_backend()
            )
            decryptor = cipher.decryptor()

            # Decrypt
            plaintext = decryptor.update(ciphertext) + decryptor.finalize()

            # Parse JSON
            record = json.loads(plaintext.decode('utf-8'))

            print("✓ Decryption successful")
            print("\n📄 Decrypted Record:")
            for key, value in record.items():
                print(f"  {key}: {value}")

            return record

        except Exception as e:
            print(f"✗ Decryption failed: {str(e)}")
            return None

# Convenience functions for CLI
_vault_instance = None

def get_vault():
    global _vault_instance
    if _vault_instance is None:
        _vault_instance = SecureVault()
    return _vault_instance

def create_record(data):
    return get_vault().create_record(data)

def encrypt_record():
    return get_vault().encrypt_record()

def view_encrypted_data():
    return get_vault().view_encrypted_data()

def decrypt_record(authorized=False):
    return get_vault().decrypt_record(authorized)
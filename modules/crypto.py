"""
PyC2 - Encryption Module
AES-256 encrypted communications for C2 traffic
Educational purpose: understand how security tools protect data in transit
"""

import os
import base64
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding, hashes, hmac
from cryptography.hazmat.backends import default_backend

# ── Shared secret key (both server and agent must use same key) ───────
# In a real pentest tool this would be exchanged securely
SHARED_KEY = b"PyC2SecretKey123PyC2SecretKey123"  # 32 bytes = AES-256

def encrypt(plaintext: str) -> str:
    """Encrypt a string using AES-256-CBC and return base64 string."""
    try:
        # Generate random IV for each message
        iv        = os.urandom(16)
        key       = SHARED_KEY

        # Pad plaintext to block size
        padder    = padding.PKCS7(128).padder()
        padded    = padder.update(plaintext.encode()) + padder.finalize()

        # Encrypt
        cipher    = Cipher(algorithms.AES(key), modes.CBC(iv),
                           backend=default_backend())
        encryptor = cipher.encryptor()
        ciphertext = encryptor.update(padded) + encryptor.finalize()

        # Return IV + ciphertext as base64
        encrypted = base64.b64encode(iv + ciphertext).decode()
        return encrypted

    except Exception as e:
        return plaintext  # fallback to plaintext on error

def decrypt(encrypted_b64: str) -> str:
    """Decrypt a base64 AES-256-CBC string and return plaintext."""
    try:
        key       = SHARED_KEY
        raw       = base64.b64decode(encrypted_b64)

        # Split IV and ciphertext
        iv         = raw[:16]
        ciphertext = raw[16:]

        # Decrypt
        cipher    = Cipher(algorithms.AES(key), modes.CBC(iv),
                           backend=default_backend())
        decryptor = cipher.decryptor()
        padded    = decryptor.update(ciphertext) + decryptor.finalize()

        # Remove padding
        unpadder  = padding.PKCS7(128).unpadder()
        plaintext = unpadder.update(padded) + unpadder.finalize()

        return plaintext.decode()

    except Exception as e:
        return encrypted_b64  # fallback on error

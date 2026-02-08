import secrets
import string
from cryptography.fernet import Fernet

class CryptoManager:
    @staticmethod
    def generate_key():
        """Generates a URL-safe base64-encoded 32-byte key."""
        return Fernet.generate_key()

    @staticmethod
    def encrypt_data(data: bytes, key: bytes) -> bytes:
        """Encrypts bytes using Fernet."""
        f = Fernet(key)
        return f.encrypt(data)

    @staticmethod
    def decrypt_data(encrypted_data: bytes, key: bytes) -> bytes:
        """Decrypts bytes using Fernet."""
        f = Fernet(key)
        return f.decrypt(encrypted_data)

def generate_access_code(length=6):
    """Generates a cryptographically secure 6-digit numeric code."""
    return ''.join(secrets.choice(string.digits) for _ in range(length))
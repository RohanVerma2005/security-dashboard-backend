from cryptography.fernet import Fernet
import os

class CryptoManager:
    def __init__(self):
        self.key_file = "secret.key"
        self.key = self.load_key()
        self.cipher = Fernet(self.key)

    def load_key(self):
        """
        Loads the key from the current directory or generates a new one.
        """
        if os.path.exists(self.key_file):
            with open(self.key_file, "rb") as file:
                return file.read()
        else:
            key = Fernet.generate_key()
            with open(self.key_file, "wb") as file:
                file.write(key)
            return key

    def encrypt(self, message: str) -> str:
        """Encrypts a string."""
        # Fernet works with bytes, so we encode
        encrypted_bytes = self.cipher.encrypt(message.encode())
        return encrypted_bytes.decode() # Return as string for database

    def decrypt(self, token: str) -> str:
        """Decrypts a string."""
        decrypted_bytes = self.cipher.decrypt(token.encode())
        return decrypted_bytes.decode()
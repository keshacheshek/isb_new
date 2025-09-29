from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.serialization import load_pem_public_key, load_pem_private_key
from config import (
    DECRYPTED_FILE,
    ENCRYPTED_FILE,
    INITIAL_FILE,
    PRIVATE_KEY,
    SYMMETRIC_KEY,
    PUBLIC_KEY,
    NONCE_FILE
)
from asym_RSA import AsymRSA
from sym_ChaCha20 import ChaCha20
from generate_keys import GenerateKey
from file_manager import FileManager


class Scenario:

    @staticmethod
    def generate_keys():
        """
        Сценарий генерации ключей.
        Генерирует публичный и приватный ассиметричные ключи,
        так же генерирует симметричный ключ и ассиметрично шифрует его.
        Все ключи записываются в соответствующие файлы
        """
        file_manager = FileManager()

        private_key, public_key = GenerateKey.generate_asym_keys()
        sym_key, nonce = GenerateKey.generate_sym_key()

        file_manager.write(public_key.public_bytes(encoding=serialization.Encoding.PEM,
                                                   format=serialization.PublicFormat.SubjectPublicKeyInfo),PUBLIC_KEY, "wb")
        file_manager.write(private_key.private_bytes(encoding=serialization.Encoding.PEM,
                                                     format=serialization.PrivateFormat.TraditionalOpenSSL,
                                                     encryption_algorithm=serialization.NoEncryption()), PRIVATE_KEY, "wb")

        encrypt_sym_key = AsymRSA.encrypt_rsa(sym_key, public_key)
        file_manager.write(nonce, NONCE_FILE, "wb")
        file_manager.write(encrypt_sym_key, SYMMETRIC_KEY, "wb")

        print(f"Успешно завершен сценарий генерации ключей, сохранено в файлах: {PUBLIC_KEY}, {PRIVATE_KEY}, {SYMMETRIC_KEY}\n")


    @staticmethod
    def encrypt_text():
        """
        Сценарий шифрования текста.
        Использует заранее сгенерированные ключи и шифрует текст симметричным способом
        """
        file_manager = FileManager()

        private_bytes = file_manager.read(PRIVATE_KEY, "rb")
        private_key = load_pem_private_key(private_bytes, password=None)

        encrypted_sym_key = file_manager.read(SYMMETRIC_KEY, "rb")
        sym_key = AsymRSA.decrypt_rsa(encrypted_sym_key, private_key)
        nonce = file_manager.read(NONCE_FILE, "rb")

        text = file_manager.read(INITIAL_FILE, "r")
        encrypted_text = ChaCha20.encrypt_chacha20(text, sym_key, nonce)
        file_manager.write(encrypted_text, ENCRYPTED_FILE, "wb")

        print(f"Успешно завершен сценарий шифрования текста, записан в файле: {ENCRYPTED_FILE}\n")


    @staticmethod
    def decrypt_text():
        """
        Сценарий дешифрования текста.
        Использует заранее сгенерированные ключи и дешифрует текст симметричным способом
        """
        file_manager = FileManager()

        private_bytes = file_manager.read(PRIVATE_KEY, "rb")
        private_key = load_pem_private_key(private_bytes, password=None)
        encrypted_sym_key = file_manager.read(SYMMETRIC_KEY, "rb")
        sym_key = AsymRSA.decrypt_rsa(encrypted_sym_key, private_key)
        nonce = file_manager.read(NONCE_FILE, "rb")

        data = file_manager.read(ENCRYPTED_FILE, "rb")
        decrypted_text = ChaCha20.decrypt_chacha20(data, sym_key, nonce)
        file_manager.write(decrypted_text, DECRYPTED_FILE, "wb")

        print(f"Успешно завершен сценарий дешифрования текста, записан в файле: {DECRYPTED_FILE}\n")
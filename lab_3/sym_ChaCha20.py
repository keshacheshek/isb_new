import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms


class ChaCha20:
    """
        Класс для симметричного шифрования и дешифрования через ChaCha20
    """
    @staticmethod
    def encrypt_chacha20(text: str, key: bytes, nonce: bytes) -> bytes:
        """
        Шифрование текста по ChaCha20 симметричным ключом
        :param text: Текст для зашифровки
        :param key: Ключ шифрования
        :param nonce: Одноразовое число для шифрования
        """
        cipher = Cipher(algorithms.ChaCha20(key, nonce), mode=None)
        encryptor = cipher.encryptor()

        return encryptor.update(text.encode('utf-8'))


    @staticmethod
    def decrypt_chacha20(encrypt_text: bytes, key: bytes, nonce: bytes) -> bytes:
        """
        Дешифрование текста по ChaCha20 симметричным ключом
        :param encrypt_text: Зашифрованный текст
        :param key: Ключ для дешифрования
        :param nonce: Одноразовое число использовавшееся при шифровании
        """
        cipher = Cipher(algorithms.ChaCha20(key, nonce), mode=None)
        decryptor = cipher.decryptor()

        return decryptor.update(encrypt_text)



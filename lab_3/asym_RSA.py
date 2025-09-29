from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes

class AsymRSA:
    """
        Класс асимметричного шифрования и дешифрования через RSA
    """
    @staticmethod
    def encrypt_rsa(text: bytes, public_key):
        """
        Ассиметричное шифрование текста по публичному ключу
        :param text: Текст для зашифровки
        :param public_key: Публичный ключ для шифрования
        """
        return public_key.encrypt(text, padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()),algorithm=hashes.SHA256(),label=None))


    @staticmethod
    def decrypt_rsa(encrypted_text: bytes, private_key) -> bytes:
        """
        Ассиметричное дешифрование текста по приватному ключу
        :param encrypted_text: Зашифрованный текст
        :param private_key: Приватный ключ для дешифрования
        """
        return private_key.decrypt(encrypted_text, padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()),
                                                           algorithm=hashes.SHA256(), label=None))



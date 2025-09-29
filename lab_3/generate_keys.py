import os
from cryptography.hazmat.primitives.asymmetric import rsa


class GenerateKey:
    """
        Класс для генерации ключей
    """

    @staticmethod
    def generate_sym_key() -> tuple:
        """
        Создает симметричный ключ (256 бит) и одноразовое случайное число (128 бит)
        :return: Кортеж из симметричного ключ и одноразового случайного числа
        """
        key_size = 32  # 256 бит = 32 байта
        nonce_size = 16  # 128 бит = 16 байтов

        key = os.urandom(key_size)
        nonce = os.urandom(nonce_size)

        return key, nonce

    @staticmethod
    def generate_asym_keys() -> tuple:
        """
        Создает пару асимметричных ключей RSA
        :return: Кортеж из приватного и публичного ключей
        """
        key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=2048
        )
        return key, key.public_key()


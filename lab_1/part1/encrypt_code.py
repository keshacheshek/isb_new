from constants import ALPHABET, REPLACEMENT


def normaliz_text(text: str) -> str:
    text = text.upper()
    for i, repl in REPLACEMENT.items():
        text = text.replace(i, repl)
    return text


def the_vigener_сipher(text: str, key: str):
    """
    Реализация Шифра Виженера
    :param text: Текст, который нужно зашифровать
    :param key: Ключ шифрования
    :return: зашифрованный текст
    """

    encText = []
    text = normaliz_text(text).upper()
    key = normaliz_text(key).upper()

    for i, char in enumerate(text):
        if char not in ALPHABET:
            raise ValueError(f"Символ отсутствует в алфавите!")
        text_id = ALPHABET.index(char)
        key_id = ALPHABET.index(key[i % len(key)])
        encText.append(ALPHABET[(text_id + key_id) % len(ALPHABET)])
    return ''.join(encText)
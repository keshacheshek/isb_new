from constants import KEY_FA_PATH
from work_text import write_file, read_file
from constants import ENCRYPTED_PATH, DECRYPTED_PATH , KEY_PATH
from frequency_analysis import frequency_analysis


def get_key(key_file: str, ) -> dict:
    """
    Изымаем ключ дешифровки
    :param key_file: Строка с ключом в формате "ключ -> значение", разделенные переносами строк
    :return: Словарь с ключом
    """
    sep = '\n'
    pair_sep = '->'
    key_dict = {}

    for pair in key_file.split(sep):
        pair = pair.strip()

        if not pair:
            continue

        parts = pair.split(pair_sep, 1)

        if len(parts) != 2:
            continue

        key, value = parts

        key = key.strip()
        value = value.strip()
        if value == '':
            value = ' '

        key_dict[key] = value

    return key_dict


def decrypt_text(text: str, key: dict) -> str:
    '''
    Дешифруем текст при помощи ключа
    :param text: Зашифрованный текст
    :param key: Ключ дешифровки
    :return: Расшифрованный текст
    '''
    dec_text = []
    for char in text:
        dec_text.append(key.get(char, char))
    return ''.join(dec_text)


def main():
    try:
        frequency_analysis(ENCRYPTED_PATH, KEY_FA_PATH)

        encoded_text = read_file(ENCRYPTED_PATH)

        key = get_key(read_file(KEY_PATH))

        decrypted_text = decrypt_text(encoded_text, key)

        write_file(DECRYPTED_PATH, decrypted_text)

    except Exception as e:
        print(f"Ошибка: {e}")


if __name__ == "__main__":
    main()

main()
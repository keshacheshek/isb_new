import argparse

from encrypt_code import the_vigener_сipher
from constants import ENCRYPTED_PATH, DECRYPTED_PATH, KEY_PATH


def arg_parser() -> tuple[str, str]:
    """
    Парсинг аргументов командной строки
    :return: кортеж из пути до текста и ключа шифра
    """
    parser = argparse.ArgumentParser()
    parser.add_argument('original_text', type=str, help='')
    parser.add_argument('key', type=str, help='')
    args = parser.parse_args()
    return args.original_text, args.key


def read_file(file_name) -> str:
    """

    :param file_name:
    :return:
    """
    with open(file_name, 'r', encoding='utf-8') as file:
        return file.read()


def write_file(file_path, text):
    """
    Записываем данные в файл
    :param file_path: Путь до файла
    :param text: Текст записываемый в файл
    """
    with open(file_path, 'w', encoding='utf-8') as file:
        file.write(text)


def main():
    try:
        text = read_file(DECRYPTED_PATH)
        key = read_file(KEY_PATH)
        enc_text = the_vigener_сipher(text, key)

        write_file(ENCRYPTED_PATH, enc_text)

        print("Текст зашифрован")

    except Exception as e:
        print(f"Ошибка: {e}")


if __name__ == "__main__":
    main()
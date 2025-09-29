import argparse


def dict_to_str(my_dict: dict, sep='\n') -> str:
    """
    Преобразует словарь в строку
    :param my_dict:  Преобразуемый словарь
    :param sep: Разделитель между элементами (по умолчанию новая строка)
    :return: Строку со содержимым словаря
    """
    return sep.join(f"{k} -> {v}" for k, v in my_dict.items())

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
    Читаем файл
    :param file_name: Путь до файла
    :return: Строку с содержанием файла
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
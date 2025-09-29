from work_text import write_file, read_file, dict_to_str
from constants import ENCRYPTED_ALPHABET_PATH, RUSSIAN_FREQ

def frequency_analysis(encrypted_peth: str, key_path: str):
    '''
    Выполняем частотный анализ для текста
    :param encrypted_peth: Путь до текста для анализа
    :param key_path: Путь до файла куда записать полученный ключ путем ЧА
    '''

    enc_text = read_file(encrypted_peth)

    count_char = {}
    len_text = len(enc_text)

    for char in enc_text:
        if char == '\n':
            continue
        count_char[char] = count_char.get(char, 0) + 1

    for char in count_char:
        count_char[char] = round(count_char.get(char) / len_text, 6)

    count_char = dict(sorted(count_char.items(), key=lambda item: item[1], reverse=True))

    key = {k1: k2 for k1, k2 in zip(count_char.keys(), RUSSIAN_FREQ.keys())}

    write_file(key_path, dict_to_str(key))

    alphabet = ''

    for char, value in count_char.items():
        alphabet += char

    write_file(ENCRYPTED_ALPHABET_PATH, alphabet)




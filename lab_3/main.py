import os
import argparse
from scenaries import Scenario


def main():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required = True)
    group.add_argument('-gen', '--generation', help='Запускает режим генерации ключей', action='store_true')
    group.add_argument('-enc', '--encryption', help='Запускает режим шифрования', action='store_true')
    group.add_argument('-dec', '--decryption', help='Запускает режим дешифрования', action='store_true')

    args = parser.parse_args()

    try:
        if args.generation:
            Scenario.generate_keys()
        elif args.encryption:
            Scenario.encrypt_text()
        elif args.decryption:
            Scenario.decrypt_text()
        else:
            print("Ошибка: Выбран не существующий вариант")

    except Exception as e:
        print(f"Произошла критическая ошибка: {e}")


if __name__ == "__main__":
    main()
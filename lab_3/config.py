import json

try:
    with open("settings.json", 'r', encoding='utf-8') as js:
        config = json.load(js)

    INITIAL_FILE = config["initial_file"]
    ENCRYPTED_FILE = config["encrypted_file"]
    DECRYPTED_FILE = config["decrypted_file"]
    SYMMETRIC_KEY = config["symmetric_key"]
    PUBLIC_KEY = config["public_key"]
    PRIVATE_KEY = config["secret_key"]
    NONCE_FILE = config["nonce_file"]

except FileNotFoundError:
    print("Файл settings.json не найден.")

except Exception as e:
    print(f"Ошибка при загрузке конфигурационных данных: {e}")
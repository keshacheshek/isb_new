import json

class FileManager:
    _path_file: str = ""
    _method: str = ""

    def __init__(self, path_file="", method=""):
        self._path_file = path_file
        self._method = method

    def read(self, path_file="", method=""):
        try:
            if path_file != "":
                self._path_file = path_file
            else: self._path_file = self._path_file

            if method != "":
                self._method = method
            else:  self._method = self._method

            if self._method != "r":
                with open(self._path_file, self._method) as f:
                    return f.read()
            else:
                with open(self._path_file, self._method, encoding='utf-8') as f:
                    return f.read()

        except Exception as ex:
            raise Exception(f"Ошибка чтения: {ex}")

    def write(self, data, path_file="", method=""):
        try:
            if path_file != "":
                self._path_file = path_file
            else: self._path_file = self._path_file

            if method != "":
                self._method = method
            else: self._method = self._method

            with open(self._path_file, self._method) as f:
                f.write(data)

        except Exception as ex:
            raise Exception(f"Ошибка записи: {ex}")
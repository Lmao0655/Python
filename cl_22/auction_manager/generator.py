import hashlib

class Generator:
    @staticmethod
    def generate_code(level: str, product_id: int) -> str:
        """
        Генерирует почетный код продукта.
        :param level: str
                Уровень почетного кода (например, "Gold", "Silver", "Bronze").
        :param product_id:  int
                Уникальный идентификатор продукта.
        :return:
                str: Сгенерированный почетный код в виде MD5-хэша.
        """
        return hashlib.md5(f"{level}-{product_id}".encode('utf-8')).hexdigest()

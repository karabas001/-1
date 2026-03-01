class Book:
    """ Базовый класс книги. """
    def __init__(self, name: str, author: str):
        self.name = name
        self.author = author

    def name(self) -> str:
        return self._name

    def author(self) -> str:
        return self._author

    def __str__(self):
        return f"Книга {self.name}. Автор {self.author}"

    def __repr__(self):
        return f"{self.__class__.__name__}(name={self.name!r}, author={self.author!r})"


class PaperBook:
    def __init__(self, name: str, author: str, pages: int):
        super().__init__(name, author)
        self.pages = pages

    def pages(self) -> int:
        return self._pages

    def pages(self, value) -> None:
        if not isinstance(value, int):
            raise TypeError('Количество страниц должно быть типом int')
        if value <= 0:
            raise ValueError("Количество страниц должно быть целым положительным числом")
        self._pages = value

    def __str__(self):
        return f"{super().__str__()}. Страниц: {self.pages}"

class AudioBook:
    def __init__(self, name: str, author: str, duration: float):
        super().__init__(name, author)
        self._duration = duration

    def duration(self) -> float:
        return self._duration

    def duration(self, value) -> None:
        if not isinstance(value, float):
            raise TypeError('Продолжительность должно быть типом float')
        if value <= 0:
            raise ValueError('Продожительность должно быть положительным числом')
        self._duration = value

        def __str__(self):
            return f"{super().__str__()}. Продолжительность: {self.duration}"

        def __repr__(self):
            return f"{self.__class__.__name__}(name={self.name!r}, author={self.author!r}, duration={self.duration})"
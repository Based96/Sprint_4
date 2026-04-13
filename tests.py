import pytest
from main import BooksCollector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    @pytest.mark.parametrize("book_name", [
        "Азазель",
        "А" * 40,
        "Книга с очень длинным названием до сорока",
        "А"])

    def test_add_new_book_success(self, book_name):
        collector = BooksCollector()
        collector.add_new_book(book_name)
        assert book_name in collector.get_books_genre()
        assert collector.get_book_genre(book_name) == ""

    def test_add_new_book_duplicate_fail(self):
        collector = BooksCollector()
        book_name = "Хорошая книжка"
        collector.add_new_book(book_name)
        collector.add_new_book(book_name)  # повторная попытка
        assert len(collector.get_books_genre()) == 1

#Проверяем, что жанр успешно устанавливается книге

    def test_set_book_genre_success(self):
        collector = BooksCollector()
        collector.add_new_book("Азазель")
        collector.set_book_genre("Азазель", "Детективы")
        assert collector.get_book_genre("Азазель") == "Детективы"

#Проверяем, что возвращается правильный жанр книги

    def test_get_book_genre_returns_correct_genre(self):
        collector = BooksCollector()
        collector.add_new_book("Гарри Поттер")
        collector.set_book_genre("Гарри Поттер", "Фантастика")
        assert collector.get_book_genre("Гарри Поттер") == "Фантастика"

#Проверяем, что жанр не устанавливается, если жанр не входит в список genre

    def test_set_book_genre_invalid_genre_fail(self):
        collector = BooksCollector()
        collector.add_new_book("Граф Монте-Кристо")
        collector.set_book_genre("Граф Монте-Кристо", "Роман")
        assert collector.get_book_genre("Граф Монте-Кристо") == ""

#Проверяем метод get_book_genre

    def test_get_book_genre_returns_correct_genre(self):
        collector = BooksCollector()
        collector.add_new_book("Гарри Поттер")
        collector.set_book_genre("Гарри Поттер", "Фантастика")
        assert collector.get_book_genre("Гарри Поттер") == "Фантастика"

#Проверяем метод get_books_with_specific_genre

    def test_get_books_with_specific_genre_multiple_books(self):
        collector = BooksCollector()
        collector.add_new_book("Книга 1")
        collector.add_new_book("Книга 2")
        collector.add_new_book("Книга 3")
        collector.set_book_genre("Книга 1", "Ужасы")
        collector.set_book_genre("Книга 2", "Комедии")
        collector.set_book_genre("Книга 3", "Комедии")
        result = collector.get_books_with_specific_genre("Комедии")
        assert result == ["Книга 2", "Книга 3"]

#Проверяем метод get_books_for_children

    @pytest.mark.parametrize("genre, expected_for_children",
    [("Фантастика", True),
    ("Мультфильмы", True),
    ("Комедии", True),
    ("Ужасы", False),
    ("Детективы", False)])

    def test_get_books_for_children_filter_by_genre(self, genre, expected_for_children):
        collector = BooksCollector()
        book_name = f"Книга жанра {genre}"
        collector.add_new_book(book_name)
        collector.set_book_genre(book_name, genre)
        children_books = collector.get_books_for_children()
        if expected_for_children:
            assert book_name in children_books
        else:
            assert book_name not in children_books

#Проверяем метод add_book_in_favorites

    def test_add_book_in_favorites_success(self):
        collector = BooksCollector()
        collector.add_new_book("Классная книга")
        collector.add_book_in_favorites("Классная книга")
        assert "Классная книга" in collector.get_list_of_favorites_books()

#Проверяем метод delete_book_from_favorites

    def test_delete_book_from_favorites_success(self):
        collector = BooksCollector()
        collector.add_new_book("Удаляемая книга")
        collector.add_book_in_favorites("Удаляемая книга")
        collector.delete_book_from_favorites("Удаляемая книга")
        assert "Удаляемая книга" not in collector.get_list_of_favorites_books()

#Проверяем метод get_list_of_favorites_books

    def test_get_list_of_favorites_books_returns_list(self):
        collector = BooksCollector()
        collector.add_new_book("Книга 1")
        collector.add_new_book("Книга 2")
        collector.add_book_in_favorites("Книга 1")
        collector.add_book_in_favorites("Книга 2")

        favorites = collector.get_list_of_favorites_books()
        assert favorites == ["Книга 1", "Книга 2"]

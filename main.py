"""Консольное приложение для поиска фильмов в базе данных Sakila."""

from colorama import Fore, Style, init

from mysql_connector import (
    search_by_keyword,
    count_by_keyword,
    search_by_genre_and_year,
    count_by_genre_and_year,
    get_all_genres,
    get_year_range,
    VALID_RATINGS,
)
from log_writer import log_search
from log_stats import get_popular_queries, get_recent_queries
from formatter import (
    format_films,
    format_popular_queries,
    format_recent_queries,
    export_films_to_csv,
)

# Инициализация цветного вывода
init(autoreset=False)

PAGE_SIZE = 10


def show_menu():
    """Отображает главное меню приложения."""
    print(f"\n{Fore.CYAN}{'=' * 50}")
    print("   Поиск фильмов — база данных Sakila")
    print(f"{'=' * 50}{Style.RESET_ALL}")
    print(f"  {Fore.GREEN}1.{Style.RESET_ALL} Поиск по ключевому слову")
    print(f"  {Fore.GREEN}2.{Style.RESET_ALL} Поиск по жанру и диапазону годов")
    print(f"  {Fore.GREEN}3.{Style.RESET_ALL} Популярные запросы")
    print(f"  {Fore.GREEN}4.{Style.RESET_ALL} Последние запросы")
    print(f"  {Fore.RED}0.{Style.RESET_ALL} Выход")
    print(f"{Fore.CYAN}{'=' * 50}{Style.RESET_ALL}")


def ask_rating_filter():
    """Спрашивает у пользователя фильтр по рейтингу.

    Returns:
        Рейтинг (str) или None, если не указан.
    """
    ratings_str = ", ".join(VALID_RATINGS)
    print(f"\nДоступные рейтинги: {Fore.YELLOW}{ratings_str}{Style.RESET_ALL}")
    rating_input = input(
        "Фильтр по рейтингу (Enter — без фильтра): "
    ).strip().upper()

    if not rating_input:
        return None
    if rating_input in VALID_RATINGS:
        return rating_input

    print(f"{Fore.RED}Неизвестный рейтинг.{Style.RESET_ALL}")
    return None


def ask_export(films):
    """Предлагает экспортировать результаты в CSV."""
    answer = input(
        "\nСохранить результаты в CSV? (д/н): "
    ).strip().lower()
    if answer in ("д", "y", "да", "yes"):
        filepath = export_films_to_csv(films)
        print(f"{Fore.GREEN}Сохранено: {filepath}{Style.RESET_ALL}")


def handle_keyword_search():
    """Обрабатывает поиск фильмов по ключевому слову."""
    keyword = input("\nВведите ключевое слово для поиска: ").strip()
    if not keyword:
        print("Ключевое слово не может быть пустым.")
        return

    rating = ask_rating_filter()

    total = count_by_keyword(keyword, rating=rating)
    print(f"\nНайдено фильмов: {Fore.GREEN}{total}{Style.RESET_ALL}")

    if total == 0:
        return

    params = {"keyword": keyword}
    if rating:
        params["rating"] = rating
    log_search("keyword", params, total)

    all_films = []
    offset = 0
    while offset < total:
        films = search_by_keyword(
            keyword, rating=rating, limit=PAGE_SIZE, offset=offset
        )
        all_films.extend(films)
        format_films(films)
        offset += PAGE_SIZE

        if offset < total:
            remaining = total - offset
            answer = input(
                f"\nПоказать ещё {min(remaining, PAGE_SIZE)} "
                f"из {remaining}? (д/н): "
            ).strip().lower()
            if answer not in ("д", "y", "да", "yes"):
                break

    ask_export(all_films)


def handle_genre_year_search():
    """Обрабатывает поиск фильмов по жанру и диапазону годов."""
    # Показываем доступные жанры
    genres = get_all_genres()
    print(f"\n{Fore.CYAN}Доступные жанры:{Style.RESET_ALL}")
    for i, genre in enumerate(genres, 1):
        print(f"  {Fore.GREEN}{i:2}.{Style.RESET_ALL} {genre}")

    # Показываем диапазон годов
    min_year, max_year = get_year_range()
    print(
        f"\nГоды выпуска в базе: "
        f"{Fore.YELLOW}{min_year} — {max_year}{Style.RESET_ALL}"
    )

    # Ввод жанра
    genre_input = input("\nВведите номер или название жанра: ").strip()
    if not genre_input:
        print("Жанр не указан.")
        return

    genre = _resolve_genre(genre_input, genres)
    if not genre:
        print("Жанр не найден.")
        return

    # Ввод диапазона годов
    try:
        year_from = int(input(f"Год от ({min_year}): ").strip())
        year_to = int(input(f"Год до ({max_year}): ").strip())
    except ValueError:
        print("Некорректный ввод года.")
        return

    rating = ask_rating_filter()

    total = count_by_genre_and_year(genre, year_from, year_to, rating=rating)
    print(f"\nНайдено фильмов: {Fore.GREEN}{total}{Style.RESET_ALL}")

    params = {"genre": genre, "year_from": year_from, "year_to": year_to}
    if rating:
        params["rating"] = rating

    if total == 0:
        return

    log_search("genre_year", params, total)

    all_films = []
    offset = 0
    while offset < total:
        films = search_by_genre_and_year(
            genre, year_from, year_to,
            rating=rating, limit=PAGE_SIZE, offset=offset
        )
        all_films.extend(films)
        format_films(films)
        offset += PAGE_SIZE

        if offset < total:
            remaining = total - offset
            answer = input(
                f"\nПоказать ещё {min(remaining, PAGE_SIZE)} "
                f"из {remaining}? (д/н): "
            ).strip().lower()
            if answer not in ("д", "y", "да", "yes"):
                break

    ask_export(all_films)


def _resolve_genre(genre_input, genres):
    """Определяет жанр по номеру или названию.

    Args:
        genre_input: строка ввода пользователя (номер или название)
        genres: список доступных жанров

    Returns:
        Название жанра или None, если не найден.
    """
    try:
        idx = int(genre_input)
        if 1 <= idx <= len(genres):
            return genres[idx - 1]
    except ValueError:
        pass

    for genre in genres:
        if genre.lower() == genre_input.lower():
            return genre
    return None


def handle_popular_queries():
    """Отображает 5 самых популярных запросов."""
    queries = get_popular_queries(limit=5)
    format_popular_queries(queries)


def handle_recent_queries():
    """Отображает 5 последних уникальных запросов."""
    queries = get_recent_queries(limit=5)
    format_recent_queries(queries)


def main():
    """Главный цикл приложения."""
    actions = {
        "1": handle_keyword_search,
        "2": handle_genre_year_search,
        "3": handle_popular_queries,
        "4": handle_recent_queries,
    }

    print(
        f"\n{Fore.CYAN}Добро пожаловать в приложение "
        f"поиска фильмов!{Style.RESET_ALL}"
    )

    while True:
        show_menu()
        choice = input("\nВыберите действие: ").strip()

        if choice == "0":
            print(f"\n{Fore.CYAN}До свидания!{Style.RESET_ALL}")
            break

        action = actions.get(choice)
        if action:
            try:
                action()
            except KeyboardInterrupt:
                print("\n\nДействие прервано.")
            except Exception as e:
                print(f"\n{Fore.RED}Ошибка: {e}{Style.RESET_ALL}")
        else:
            print(f"{Fore.RED}Неверный выбор. Попробуйте снова.{Style.RESET_ALL}")


if __name__ == "__main__":
    main()

"""Модуль для форматированного вывода данных в консоль."""

import csv
import os
from tabulate import tabulate
from colorama import Fore, Style


def format_films(films):
    """Форматирует список фильмов в виде таблицы."""
    if not films:
        print(f"\n{Fore.YELLOW}Фильмы не найдены.{Style.RESET_ALL}")
        return

    headers = ["#", "Название", "Год", "Рейтинг", "Длина", "Цена"]
    rows = []
    for i, f in enumerate(films, 1):
        rating = _colorize_rating(f["rating"])
        rows.append([
            i,
            f["title"],
            f["release_year"],
            rating,
            f"{f['length']} мин" if f["length"] else "—",
            f"{f['rental_rate']}$",
        ])

    print()
    print(tabulate(rows, headers=headers, tablefmt="rounded_grid"))


def format_popular_queries(queries):
    """Форматирует список популярных запросов."""
    if not queries:
        print(f"\n{Fore.YELLOW}История запросов пуста.{Style.RESET_ALL}")
        return

    headers = ["#", "Тип поиска", "Параметры", "Кол-во запросов"]
    rows = []
    for i, q in enumerate(queries, 1):
        search_type = q["_id"]["search_type"]
        params = q["_id"]["params"]
        params_str = _format_params(search_type, params)
        rows.append([i, _type_label(search_type), params_str, q["count"]])

    print(f"\n{Fore.CYAN} Популярные запросы:{Style.RESET_ALL}")
    print(tabulate(rows, headers=headers, tablefmt="rounded_grid"))


def format_recent_queries(queries):
    """Форматирует список последних запросов."""
    if not queries:
        print(f"\n{Fore.YELLOW}История запросов пуста.{Style.RESET_ALL}")
        return

    headers = ["#", "Тип поиска", "Параметры", "Результатов", "Время"]
    rows = []
    for i, q in enumerate(queries, 1):
        search_type = q["_id"]["search_type"]
        params = q["_id"]["params"]
        params_str = _format_params(search_type, params)
        rows.append([
            i,
            _type_label(search_type),
            params_str,
            q["results_count"],
            q["timestamp"][:19],
        ])

    print(f"\n{Fore.CYAN} Последние запросы:{Style.RESET_ALL}")
    print(tabulate(rows, headers=headers, tablefmt="rounded_grid"))


def export_films_to_csv(films, filename="films_export.csv"):
    """Сохраняет список фильмов в CSV-файл.

    Returns:
        Полный путь к сохранённому файлу.
    """
    filepath = os.path.join(os.getcwd(), filename)
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Title", "Year", "Rating", "Length", "Price", "Description"])
        for film in films:
            length = f"{film['length']} min" if film["length"] else ""
            writer.writerow([
                film["title"],
                film["release_year"],
                film["rating"],
                length,
                f"{film['rental_rate']}$",
                film["description"],
            ])
    return filepath


def _colorize_rating(rating):
    """Подсвечивает рейтинг цветом."""
    colors = {
        "G": Fore.GREEN,
        "PG": Fore.CYAN,
        "PG-13": Fore.YELLOW,
        "R": Fore.RED,
        "NC-17": Fore.MAGENTA,
    }
    color = colors.get(rating, "")
    return f"{color}{rating}{Style.RESET_ALL}"


def _type_label(search_type):
    """Возвращает читаемое название типа поиска."""
    labels = {
        "keyword": "По ключевому слову",
        "genre_year": "По жанру и году",
    }
    return labels.get(search_type, search_type)


def _format_params(search_type, params):
    """Форматирует параметры запроса в строку."""
    if search_type == "keyword":
        return f'"{params.get("keyword", "")}"'
    elif search_type == "genre_year":
        genre = params.get("genre", "")
        year_from = params.get("year_from", "")
        year_to = params.get("year_to", "")
        return f"{genre}, {year_from}–{year_to}"
    return str(params)

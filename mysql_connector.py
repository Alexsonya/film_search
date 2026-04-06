"""Модуль для подключения к MySQL и выполнения поисковых запросов."""

import pymysql
from config import MYSQL_CONFIG

VALID_RATINGS = ("G", "PG", "PG-13", "R", "NC-17")


def get_connection():
    """Создаёт и возвращает подключение к MySQL."""
    return pymysql.connect(**MYSQL_CONFIG, cursorclass=pymysql.cursors.DictCursor)


def search_by_keyword(keyword, rating=None, limit=10, offset=0):
    """Поиск фильмов по ключевому слову в названии."""
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            sql = """
                SELECT f.film_id, f.title, f.description,
                       f.release_year, f.rating, f.length, f.rental_rate
                FROM film f
                WHERE f.title LIKE %s
            """
            params = [f"%{keyword}%"]
            if rating:
                sql += " AND f.rating = %s"
                params.append(rating)
            sql += " ORDER BY f.title LIMIT %s OFFSET %s"
            params.extend([limit, offset])
            cur.execute(sql, params)
            return cur.fetchall()
    finally:
        conn.close()


def count_by_keyword(keyword, rating=None):
    """Считает общее количество фильмов по ключевому слову."""
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            sql = "SELECT COUNT(*) AS cnt FROM film WHERE title LIKE %s"
            params = [f"%{keyword}%"]
            if rating:
                sql += " AND rating = %s"
                params.append(rating)
            cur.execute(sql, params)
            return cur.fetchone()["cnt"]
    finally:
        conn.close()


def search_by_genre_and_year(genre, year_from, year_to,
                             rating=None, limit=10, offset=0):
    """Поиск фильмов по жанру и диапазону годов."""
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            sql = """
                SELECT f.film_id, f.title, f.description,
                       f.release_year, f.rating, f.length, f.rental_rate
                FROM film f
                JOIN film_category fc ON f.film_id = fc.film_id
                JOIN category c ON fc.category_id = c.category_id
                WHERE c.name = %s
                  AND f.release_year BETWEEN %s AND %s
            """
            params = [genre, year_from, year_to]
            if rating:
                sql += " AND f.rating = %s"
                params.append(rating)
            sql += " ORDER BY f.title LIMIT %s OFFSET %s"
            params.extend([limit, offset])
            cur.execute(sql, params)
            return cur.fetchall()
    finally:
        conn.close()


def count_by_genre_and_year(genre, year_from, year_to, rating=None):
    """Считает общее количество фильмов по жанру и диапазону годов."""
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            sql = """
                SELECT COUNT(*) AS cnt
                FROM film f
                JOIN film_category fc ON f.film_id = fc.film_id
                JOIN category c ON fc.category_id = c.category_id
                WHERE c.name = %s
                  AND f.release_year BETWEEN %s AND %s
            """
            params = [genre, year_from, year_to]
            if rating:
                sql += " AND f.rating = %s"
                params.append(rating)
            cur.execute(sql, params)
            return cur.fetchone()["cnt"]
    finally:
        conn.close()


def get_all_genres():
    """Возвращает список всех жанров из таблицы category."""
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT name FROM category ORDER BY name")
            return [row["name"] for row in cur.fetchall()]
    finally:
        conn.close()


def get_year_range():
    """Возвращает минимальный и максимальный год выпуска фильмов."""
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT MIN(release_year) AS min_year, "
                "MAX(release_year) AS max_year FROM film"
            )
            row = cur.fetchone()
            return row["min_year"], row["max_year"]
    finally:
        conn.close()

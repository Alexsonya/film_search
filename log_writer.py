"""Модуль для записи поисковых запросов в MongoDB."""

from datetime import datetime
from pymongo import MongoClient
from config import MONGO_URI, MONGO_DB, MONGO_COLLECTION


def get_collection():
    """Возвращает коллекцию MongoDB для логирования."""
    client = MongoClient(MONGO_URI)
    db = client[MONGO_DB]
    return client, db[MONGO_COLLECTION]


def log_search(search_type, params, results_count):
    """Записывает поисковый запрос в MongoDB.

    Args:
        search_type: тип поиска ("keyword" или "genre_year")
        params: словарь с параметрами поиска
        results_count: количество найденных результатов
    """
    client, collection = get_collection()
    try:
        document = {
            "timestamp": datetime.now().isoformat(),
            "search_type": search_type,
            "params": params,
            "results_count": results_count,
        }
        collection.insert_one(document)
    except Exception as e:
        print(f"\n[!] Ошибка записи в MongoDB: {e}")
    finally:
        client.close()

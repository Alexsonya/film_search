"""Модуль для получения статистики запросов из MongoDB."""

from log_writer import get_collection


def get_popular_queries(limit=5):
    """Возвращает топ популярных запросов по частоте.

    Группирует запросы по типу и параметрам, сортирует по количеству.
    """
    client, collection = get_collection()
    try:
        pipeline = [
            {
                "$group": {
                    "_id": {
                        "search_type": "$search_type",
                        "params": "$params",
                    },
                    "count": {"$sum": 1},
                    "last_used": {"$max": "$timestamp"},
                }
            },
            {"$sort": {"count": -1}},
            {"$limit": limit},
        ]
        return list(collection.aggregate(pipeline))
    except Exception as e:
        print(f"\n[!] Ошибка чтения из MongoDB: {e}")
        return []
    finally:
        client.close()


def get_recent_queries(limit=5):
    """Возвращает последние уникальные запросы."""
    client, collection = get_collection()
    try:
        pipeline = [
            {"$sort": {"timestamp": -1}},
            {
                "$group": {
                    "_id": {
                        "search_type": "$search_type",
                        "params": "$params",
                    },
                    "timestamp": {"$first": "$timestamp"},
                    "results_count": {"$first": "$results_count"},
                }
            },
            {"$sort": {"timestamp": -1}},
            {"$limit": limit},
        ]
        return list(collection.aggregate(pipeline))
    except Exception as e:
        print(f"\n[!] Ошибка чтения из MongoDB: {e}")
        return []
    finally:
        client.close()

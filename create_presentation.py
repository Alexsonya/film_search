"""Скрипт для генерации презентации проекта Film Search."""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# === Цвета ===
BG_DARK = RGBColor(0x1A, 0x1A, 0x2E)
BG_CARD = RGBColor(0x16, 0x21, 0x3E)
ACCENT = RGBColor(0x00, 0xD2, 0xFF)
ACCENT2 = RGBColor(0x7B, 0x2F, 0xFF)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY = RGBColor(0xCC, 0xCC, 0xCC)
GREEN = RGBColor(0x00, 0xE6, 0x76)
YELLOW = RGBColor(0xFF, 0xD6, 0x00)
ORANGE = RGBColor(0xFF, 0x6B, 0x35)


def set_slide_bg(slide, color):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_text_box(slide, left, top, width, height, text, font_size=18,
                 color=WHITE, bold=False, alignment=PP_ALIGN.LEFT, font_name="Calibri"):
    txBox = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = font_name
    p.alignment = alignment
    return tf


def add_paragraph(tf, text, font_size=18, color=WHITE, bold=False, space_before=6):
    p = tf.add_paragraph()
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = "Calibri"
    p.space_before = Pt(space_before)
    return p


def add_card(slide, left, top, width, height, color=BG_CARD):
    shape = slide.shapes.add_shape(
        1, Inches(left), Inches(top), Inches(width), Inches(height)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    shape.shadow.inherit = False
    return shape


def add_icon_text(slide, left, top, icon, title, desc, title_color=ACCENT):
    tf = add_text_box(slide, left, top, 5.2, 0.5, f"{icon}  {title}", 22, title_color, bold=True)
    add_paragraph(tf, desc, 16, LIGHT_GRAY, space_before=4)


# ============================================================
# СЛАЙД 1 — Титульный
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, BG_DARK)

add_text_box(slide, 0, 1.2, 13.333, 1, "FILM SEARCH", 54, ACCENT, bold=True, alignment=PP_ALIGN.CENTER)
add_text_box(slide, 0, 2.3, 13.333, 0.8, "Консольное приложение для поиска фильмов", 28, WHITE, alignment=PP_ALIGN.CENTER)
add_text_box(slide, 0, 3.2, 13.333, 0.6, "База данных Sakila  |  Python + MySQL + MongoDB", 20, LIGHT_GRAY, alignment=PP_ALIGN.CENTER)

add_card(slide, 3.5, 4.5, 6.333, 1.5, BG_CARD)
add_text_box(slide, 3.7, 4.65, 6, 0.5, "Sofya Iakovleva", 22, WHITE, bold=True, alignment=PP_ALIGN.CENTER)
add_text_box(slide, 3.7, 5.2, 6, 0.5, "Группа 101025-ptm  |  IT Career Hub", 16, LIGHT_GRAY, alignment=PP_ALIGN.CENTER)

# ============================================================
# СЛАЙД 2 — О проекте
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, BG_DARK)

add_text_box(slide, 0.8, 0.4, 12, 0.8, "О проекте", 40, ACCENT, bold=True)

add_card(slide, 0.8, 1.5, 11.7, 2.0)
tf = add_text_box(slide, 1.2, 1.7, 11, 1.8,
    "Film Search — интерактивное консольное приложение, которое позволяет "
    "искать фильмы в реляционной базе данных Sakila, фильтровать результаты "
    "по различным критериям и просматривать статистику поисковых запросов.",
    20, WHITE)

add_text_box(slide, 0.8, 3.8, 12, 0.6, "Ключевые задачи проекта:", 24, ACCENT2, bold=True)

items = [
    ("Работа с реляционной БД", "SQL-запросы к MySQL через PyMySQL"),
    ("Работа с NoSQL БД", "Логирование и агрегация в MongoDB"),
    ("Пользовательский интерфейс", "Цветное интерактивное меню в терминале"),
    ("Экспорт данных", "Сохранение результатов в CSV-файл"),
]
for i, (title, desc) in enumerate(items):
    y = 4.5 + i * 0.65
    add_text_box(slide, 1.2, y, 11, 0.6, f"  {title}  —  {desc}", 18, LIGHT_GRAY)

# ============================================================
# СЛАЙД 3 — Технологии
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, BG_DARK)

add_text_box(slide, 0.8, 0.4, 12, 0.8, "Технологии", 40, ACCENT, bold=True)

techs = [
    ("Python 3", "Основной язык разработки", ACCENT),
    ("MySQL + Sakila", "Реляционная БД с данными о фильмах (1000+ записей)", GREEN),
    ("MongoDB", "NoSQL для логирования поисковых запросов", ACCENT2),
    ("PyMySQL", "Драйвер для подключения к MySQL", YELLOW),
    ("PyMongo", "Драйвер для подключения к MongoDB", ORANGE),
    ("Tabulate", "Красивые таблицы в консоли", GREEN),
    ("Colorama", "Цветной вывод в терминале", ACCENT),
    ("python-dotenv", "Безопасное хранение конфигурации в .env", YELLOW),
]

for i, (name, desc, color) in enumerate(techs):
    col = i % 2
    row = i // 2
    x = 0.8 + col * 6.2
    y = 1.5 + row * 1.3
    add_card(slide, x, y, 5.8, 1.1)
    add_text_box(slide, x + 0.3, y + 0.15, 5.2, 0.4, name, 22, color, bold=True)
    add_text_box(slide, x + 0.3, y + 0.6, 5.2, 0.4, desc, 15, LIGHT_GRAY)

# ============================================================
# СЛАЙД 4 — Архитектура проекта
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, BG_DARK)

add_text_box(slide, 0.8, 0.4, 12, 0.8, "Архитектура проекта", 40, ACCENT, bold=True)

modules = [
    ("main.py", "Точка входа, главное меню,\nобработка пользовательского ввода", ACCENT, 0.8),
    ("mysql_connector.py", "SQL-запросы к MySQL:\nпоиск, подсчёт, жанры, годы", GREEN, 4.55),
    ("log_writer.py", "Запись логов поисковых\nзапросов в MongoDB", ACCENT2, 8.3),
    ("log_stats.py", "Агрегация из MongoDB:\nтоп запросов, последние", YELLOW, 0.8),
    ("formatter.py", "Форматирование таблиц,\nцвета, экспорт в CSV", ORANGE, 4.55),
    ("config.py + .env", "Конфигурация подключений\nк MySQL и MongoDB", WHITE, 8.3),
]

for i, (name, desc, color, x) in enumerate(modules):
    y = 1.5 + (i // 3) * 2.8
    add_card(slide, x, y, 3.5, 2.3)
    add_text_box(slide, x + 0.2, y + 0.3, 3.1, 0.5, name, 20, color, bold=True, alignment=PP_ALIGN.CENTER)
    add_text_box(slide, x + 0.2, y + 0.9, 3.1, 1.2, desc, 15, LIGHT_GRAY, alignment=PP_ALIGN.CENTER)

# ============================================================
# СЛАЙД 5 — Функциональность: поиск
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, BG_DARK)

add_text_box(slide, 0.8, 0.4, 12, 0.8, "Функциональность: поиск фильмов", 40, ACCENT, bold=True)

# Поиск по ключевому слову
add_card(slide, 0.8, 1.5, 5.8, 5.3)
add_text_box(slide, 1.2, 1.7, 5, 0.5, "Поиск по ключевому слову", 24, ACCENT, bold=True)
features1 = [
    "Ввод ключевого слова (часть названия)",
    "SQL LIKE-запрос к таблице film",
    "Опциональный фильтр по рейтингу",
    "Постраничный вывод по 10 фильмов",
    "Подсчёт общего количества результатов",
    "Возможность экспорта в CSV",
]
tf = add_text_box(slide, 1.2, 2.4, 5, 0.4, "", 16, LIGHT_GRAY)
for feat in features1:
    add_paragraph(tf, f"  {feat}", 16, LIGHT_GRAY, space_before=8)

# Поиск по жанру и годам
add_card(slide, 6.9, 1.5, 5.8, 5.3)
add_text_box(slide, 7.3, 1.7, 5, 0.5, "Поиск по жанру и годам", 24, GREEN, bold=True)
features2 = [
    "Список всех жанров из БД",
    "Выбор жанра по номеру или названию",
    "Указание диапазона годов выпуска",
    "JOIN film + film_category + category",
    "Опциональный фильтр по рейтингу",
    "Постраничный вывод + экспорт",
]
tf = add_text_box(slide, 7.3, 2.4, 5, 0.4, "", 16, LIGHT_GRAY)
for feat in features2:
    add_paragraph(tf, f"  {feat}", 16, LIGHT_GRAY, space_before=8)

# ============================================================
# СЛАЙД 6 — Функциональность: логирование и статистика
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, BG_DARK)

add_text_box(slide, 0.8, 0.4, 12, 0.8, "Логирование и статистика", 40, ACCENT, bold=True)

# Логирование
add_card(slide, 0.8, 1.5, 5.8, 5.3)
add_text_box(slide, 1.2, 1.7, 5, 0.5, "Логирование в MongoDB", 24, ACCENT2, bold=True)
tf = add_text_box(slide, 1.2, 2.4, 5, 0.4, "Каждый успешный поиск сохраняется:", 17, WHITE)
add_paragraph(tf, "", 10, WHITE, space_before=6)
add_paragraph(tf, '  timestamp — время запроса', 16, LIGHT_GRAY, space_before=6)
add_paragraph(tf, '  search_type — тип поиска', 16, LIGHT_GRAY, space_before=6)
add_paragraph(tf, '  params — параметры запроса', 16, LIGHT_GRAY, space_before=6)
add_paragraph(tf, '  results_count — кол-во результатов', 16, LIGHT_GRAY, space_before=6)
add_paragraph(tf, "", 10, WHITE, space_before=10)
add_paragraph(tf, "Пример документа в MongoDB:", 17, WHITE, space_before=8)
add_paragraph(tf, '  { "search_type": "keyword",', 14, YELLOW, space_before=6)
add_paragraph(tf, '    "params": {"keyword": "matrix"},', 14, YELLOW, space_before=2)
add_paragraph(tf, '    "results_count": 1 }', 14, YELLOW, space_before=2)

# Статистика
add_card(slide, 6.9, 1.5, 5.8, 5.3)
add_text_box(slide, 7.3, 1.7, 5, 0.5, "Статистика запросов", 24, GREEN, bold=True)
tf = add_text_box(slide, 7.3, 2.4, 5, 0.4, "Топ-5 популярных запросов:", 17, WHITE)
add_paragraph(tf, "  MongoDB Aggregation Pipeline", 16, LIGHT_GRAY, space_before=6)
add_paragraph(tf, "  $group по типу и параметрам", 16, LIGHT_GRAY, space_before=6)
add_paragraph(tf, "  $sort по количеству (desc)", 16, LIGHT_GRAY, space_before=6)
add_paragraph(tf, "  $limit — топ 5", 16, LIGHT_GRAY, space_before=6)
add_paragraph(tf, "", 10, WHITE, space_before=12)
add_paragraph(tf, "5 последних уникальных запросов:", 17, WHITE, space_before=8)
add_paragraph(tf, "  $sort по timestamp (desc)", 16, LIGHT_GRAY, space_before=6)
add_paragraph(tf, "  $group — дедупликация", 16, LIGHT_GRAY, space_before=6)
add_paragraph(tf, "  $first — последний timestamp", 16, LIGHT_GRAY, space_before=6)
add_paragraph(tf, "  $limit — 5 записей", 16, LIGHT_GRAY, space_before=6)

# ============================================================
# СЛАЙД 7 — SQL-запросы
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, BG_DARK)

add_text_box(slide, 0.8, 0.4, 12, 0.8, "SQL-запросы", 40, ACCENT, bold=True)

add_card(slide, 0.8, 1.5, 11.7, 2.3)
add_text_box(slide, 1.2, 1.65, 11, 0.5, "Поиск по ключевому слову", 22, ACCENT, bold=True)
sql1 = (
    "SELECT f.film_id, f.title, f.description,\n"
    "       f.release_year, f.rating, f.length, f.rental_rate\n"
    "FROM film f\n"
    "WHERE f.title LIKE %s\n"
    "  AND f.rating = %s          -- опционально\n"
    "ORDER BY f.title LIMIT %s OFFSET %s"
)
add_text_box(slide, 1.2, 2.2, 11, 1.5, sql1, 15, YELLOW, font_name="Consolas")

add_card(slide, 0.8, 4.1, 11.7, 2.8)
add_text_box(slide, 1.2, 4.25, 11, 0.5, "Поиск по жанру и диапазону годов", 22, GREEN, bold=True)
sql2 = (
    "SELECT f.film_id, f.title, f.description,\n"
    "       f.release_year, f.rating, f.length, f.rental_rate\n"
    "FROM film f\n"
    "  JOIN film_category fc ON f.film_id = fc.film_id\n"
    "  JOIN category c ON fc.category_id = c.category_id\n"
    "WHERE c.name = %s\n"
    "  AND f.release_year BETWEEN %s AND %s\n"
    "ORDER BY f.title LIMIT %s OFFSET %s"
)
add_text_box(slide, 1.2, 4.8, 11, 2, sql2, 15, YELLOW, font_name="Consolas")

# ============================================================
# СЛАЙД 8 — Безопасность и конфигурация
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, BG_DARK)

add_text_box(slide, 0.8, 0.4, 12, 0.8, "Безопасность и конфигурация", 40, ACCENT, bold=True)

add_card(slide, 0.8, 1.5, 5.8, 5.3)
add_text_box(slide, 1.2, 1.7, 5, 0.5, "Защита данных", 24, GREEN, bold=True)
tf = add_text_box(slide, 1.2, 2.4, 5, 0.4, "", 16, LIGHT_GRAY)
add_paragraph(tf, "  Параметризованные SQL-запросы", 17, WHITE, space_before=10)
add_paragraph(tf, "  Защита от SQL-инъекций через %s", 15, LIGHT_GRAY, space_before=4)
add_paragraph(tf, "", 10, WHITE, space_before=10)
add_paragraph(tf, "  Файл .env для секретов", 17, WHITE, space_before=8)
add_paragraph(tf, "  Пароли не хранятся в коде", 15, LIGHT_GRAY, space_before=4)
add_paragraph(tf, "", 10, WHITE, space_before=10)
add_paragraph(tf, "  .gitignore исключает .env", 17, WHITE, space_before=8)
add_paragraph(tf, "  Секреты не попадают в Git", 15, LIGHT_GRAY, space_before=4)
add_paragraph(tf, "", 10, WHITE, space_before=10)
add_paragraph(tf, "  .env.example как шаблон", 17, WHITE, space_before=8)
add_paragraph(tf, "  Для удобства настройки проекта", 15, LIGHT_GRAY, space_before=4)

add_card(slide, 6.9, 1.5, 5.8, 5.3)
add_text_box(slide, 7.3, 1.7, 5, 0.5, "Структура .env", 24, ACCENT2, bold=True)
env_text = (
    "# MySQL\n"
    "MYSQL_HOST=your_host\n"
    "MYSQL_USER=your_user\n"
    "MYSQL_PASSWORD=your_pass\n"
    "MYSQL_DATABASE=sakila\n"
    "\n"
    "# MongoDB\n"
    "MONGO_URI=mongodb://...\n"
    "MONGO_DB=your_db\n"
    "MONGO_COLLECTION=your_col"
)
add_text_box(slide, 7.3, 2.5, 5, 4, env_text, 16, YELLOW, font_name="Consolas")

# ============================================================
# СЛАЙД 9 — Пример использования
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, BG_DARK)

add_text_box(slide, 0.8, 0.4, 12, 0.8, "Пример использования", 40, ACCENT, bold=True)

add_card(slide, 0.8, 1.5, 11.7, 5.5)
example = (
    "==================================================\n"
    "   Поиск фильмов — база данных Sakila\n"
    "==================================================\n"
    "  1. Поиск по ключевому слову\n"
    "  2. Поиск по жанру и диапазону годов\n"
    "  3. Популярные запросы\n"
    "  4. Последние запросы\n"
    "  0. Выход\n"
    "==================================================\n"
    "\n"
    "Выберите действие: 1\n"
    "Введите ключевое слово для поиска: matrix\n"
    "Найдено фильмов: 1\n"
    "\n"
    "  #  Название          Год  Рейтинг  Длина    Цена\n"
    "  1  MATRIX SNOWMAN   1998  PG-13    56 мин   4.99$\n"
    "\n"
    "Сохранить результаты в CSV? (д/н): н"
)
add_text_box(slide, 1.3, 1.7, 11, 5.2, example, 16, GREEN, font_name="Consolas")

# ============================================================
# СЛАЙД 10 — Выводы
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, BG_DARK)

add_text_box(slide, 0, 0.5, 13.333, 0.8, "Итоги", 40, ACCENT, bold=True, alignment=PP_ALIGN.CENTER)

results = [
    ("SQL", "Параметризованные запросы, JOIN, LIKE, BETWEEN, агрегатные функции", ACCENT),
    ("NoSQL", "Запись документов, Aggregation Pipeline ($group, $sort, $limit)", GREEN),
    ("Python", "Модульная архитектура, работа с БД, форматирование, ввод-вывод", ACCENT2),
    ("Безопасность", "Защита от SQL-инъекций, .env для секретов, .gitignore", YELLOW),
    ("UX", "Цветной вывод, постраничная навигация, экспорт CSV", ORANGE),
]

for i, (title, desc, color) in enumerate(results):
    y = 1.8 + i * 1.05
    add_card(slide, 1.5, y, 10.333, 0.9)
    add_text_box(slide, 1.8, y + 0.1, 2.5, 0.7, title, 24, color, bold=True)
    add_text_box(slide, 4.3, y + 0.15, 7.2, 0.7, desc, 17, LIGHT_GRAY)

# ============================================================
# СЛАЙД 11 — Спасибо
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, BG_DARK)

add_text_box(slide, 0, 2.0, 13.333, 1, "Спасибо за внимание!", 48, ACCENT, bold=True, alignment=PP_ALIGN.CENTER)
add_text_box(slide, 0, 3.5, 13.333, 0.6, "Sofya Iakovleva  |  Группа 101025-ptm", 24, WHITE, alignment=PP_ALIGN.CENTER)
add_text_box(slide, 0, 4.3, 13.333, 0.6, "github.com/alexsonya/film_search", 20, LIGHT_GRAY, alignment=PP_ALIGN.CENTER)

# === Сохранение ===
output_path = "/home/alexsonya/film_search/Film_Search_Presentation.pptx"
prs.save(output_path)
print(f"Презентация сохранена: {output_path}")

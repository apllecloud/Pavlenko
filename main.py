import tkinter as tk
from tkinter import ttk
import random
import json
import os

# Путь к файлу истории
history_file = 'quotes_history.json'

# Предопределённые цитаты
quotes = [
    {"text": "Будь собой, все остальные уже заняты.", "author": "Оскар Уайльд", "topic": "саморазвитие"},
    {"text": "Успех — это способность идти от неудачи к неудаче, не теряя энтузиазма.", "author": "Уинстон Черчилль", "topic": "мотивация"},
    {"text": "Лучше сделать и пожалеть, чем жалеть о сделанном и не сделать.", "author": "Роберт Киосаки", "topic": "мотивация"},
    # добавьте больше цитат по желанию
]

# Загрузка истории
if os.path.exists(history_file):
    with open(history_file, 'r', encoding='utf-8') as f:
        history = json.load(f)
else:
    history = []

# Создание окна
root = tk.Tk()
root.title("Random Quote Generator")

# Сохранение истории
def save_history():
    with open(history_file, 'w', encoding='utf-8') as f:
        json.dump(history, f, ensure_ascii=False, indent=4)

# Генерация цитаты
def generate_quote():
    quote = random.choice(quotes)
    display_quote(quote)
    history.append(quote)
    save_history()
    update_history_list()

# Отобразить цитату
def display_quote(quote):
    quote_text.config(state='normal')
    quote_text.delete(1.0, tk.END)
    quote_text.insert(tk.END, f'"{quote["text"]}"\n\n- {quote["author"]} ({quote["topic"]})')
    quote_text.config(state='disabled')

# Обновление списка истории
def update_history_list(filtered=None):
    history_list.delete(0, tk.END)
    display_list = filtered if filtered is not None else history
    for q in display_list:
        history_list.insert(tk.END, f'"{q["text"]}" - {q["author"]} ({q["topic"]})')

# Фильтрация
def filter_quotes():
    author_filter = author_entry.get().strip()
    topic_filter = topic_entry.get().strip()
    filtered = history
    if author_filter:
        filtered = [q for q in filtered if q["author"].lower() == author_filter.lower()]
    if topic_filter:
        filtered = [q for q in filtered if q["topic"].lower() == topic_filter.lower()]
    update_history_list(filtered)

# Очистка фильтров
def clear_filters():
    author_entry.delete(0, tk.END)
    topic_entry.delete(0, tk.END)
    update_history_list()

# GUI компоненты
frame = ttk.Frame(root)
frame.pack(padx=10, pady=10)

quote_text = tk.Text(frame, width=60, height=5, wrap=tk.WORD, state='disabled')
quote_text.pack()

generate_button = ttk.Button(frame, text="Сгенерировать цитату", command=generate_quote)
generate_button.pack(pady=5)

# Фильтры
filter_frame = ttk.Frame(root)
filter_frame.pack(padx=10, pady=5)

ttk.Label(filter_frame, text="Автор:").grid(row=0, column=0, padx=5)
author_entry = ttk.Entry(filter_frame)
author_entry.grid(row=0, column=1, padx=5)

ttk.Label(filter_frame, text="Тема:").grid(row=0, column=2, padx=5)
topic_entry = ttk.Entry(filter_frame)
topic_entry.grid(row=0, column=3, padx=5)

filter_button = ttk.Button(filter_frame, text="Фильтр", command=filter_quotes)
filter_button.grid(row=0, column=4, padx=5)

clear_button = ttk.Button(filter_frame, text="Очистить", command=clear_filters)
clear_button.grid(row=0, column=5, padx=5)

# История
ttk.Label(root, text="История цитат:").pack(pady=5)
history_list = tk.Listbox(root, width=80, height=10)
history_list.pack()

# Инициализация
update_history_list()

root.mainloop()
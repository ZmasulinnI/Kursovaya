# -*- coding: utf-8 -*-
import subprocess
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk

def run_syntax_analyzer(file_path):
    """Вызов C++ программы для синтаксического анализа."""
    try:
        result = subprocess.run(
            ["D:/Projects/Study_to/dolgi/Kursach/Kursovaya/x64/Release/Kursovaya.exe", file_path],
            text=True,
            capture_output=True,
            check=True
        )
        return result.stdout
    except subprocess.CalledProcessError as e:
        messagebox.showerror("Ошибка", e.stderr)
        return ""

def parse_output(output):
    """Парсинг вывода C++ программы."""
    lexemes_table = []
    tree_lines = []
    triads_original = []
    triads_optimized = []

    current_section = None

    for line in output.strip().split("\n"):
        
        if not line:
            continue  # Пропускаем пустые строки

        # Определяем текущую секцию
        if line.startswith("TREE:"):
            current_section = "tree"
            continue
        elif line.startswith("Исходные триады:"):
            current_section = "triads_original"
            continue
        elif line.startswith("Триады после оптимизации:"):
            current_section = "triads_optimized"
            continue

        # Обработка строк в зависимости от текущей секции
        if current_section == "tree":
            tree_lines.append(line)
        elif current_section == "triads_original":
            triads_original.append(line)
        elif current_section == "triads_optimized":
            triads_optimized.append(line)
        else:
            parts = line.split(",", 2)
            if len(parts) == 3:
                line_number, token_type, value = parts
                lexemes_table.append({
                    '№': line_number.strip(),
                    'Тип': token_type.strip(),
                    'Значение': value.strip()
                })

    tree = "\n".join(tree_lines)
    return lexemes_table, tree, triads_original, triads_optimized

def open_file_and_analyze():
    """Выбор файла и анализ."""
    file_path = filedialog.askopenfilename(title="Выберите файл для анализа", filetypes=[("Text Files", "*.txt")])
    if file_path:
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                file_content = file.read()
                file_content_text.delete(1.0, tk.END)
                file_content_text.insert(tk.END, file_content)

            output = run_syntax_analyzer(file_path)
            if output:
                lexemes_table, tree, triads_original, triads_optimized = parse_output(output)
                display_lexemes_in_table(lexemes_table)
                display_parse_tree(tree)
                display_triads(triads_original_text, triads_original)
                display_triads(triads_cleaned_text, triads_optimized)
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось открыть файл: {e}")
    else:
        messagebox.showwarning("Файл не выбран", "Пожалуйста, выберите файл для анализа.")

def display_lexemes_in_table(lexemes_table):
    """Отображение таблицы лексем в Treeview."""
    for item in result_table.get_children():
        result_table.delete(item)

    for lexeme in lexemes_table:
        result_table.insert("", "end", values=(lexeme['№'], lexeme['Тип'], lexeme['Значение']))

def display_parse_tree(tree):
    """Отображение дерева синтаксического разбора."""
    parse_tree_text.delete(1.0, tk.END)
    parse_tree_text.insert(tk.END, tree)

def display_triads(text_widget, triads):
    """Отображение триад в текстовом поле."""
    text_widget.delete(1.0, tk.END)
    text_widget.insert(tk.END, "\n".join(triads))

# Интерфейс tkinter с современным дизайном
root = tk.Tk()
root.title("Синтаксический анализатор Порошин ИС-42")
root.geometry("1400x800")

# Настройка цветовой схемы
BG_COLOR = "#f0f0f0"
PANEL_COLOR = "#ffffff"
HEADER_COLOR = "#2c3e50"
BUTTON_COLOR = "#3498db"
BUTTON_HOVER = "#2980b9"
TEXT_COLOR = "#2c3e50"
ACCENT_COLOR = "#e74c3c"

root.configure(bg=BG_COLOR)

# Настройка стилей ttk
style = ttk.Style()
style.theme_use('clam')
style.configure('TNotebook', background=BG_COLOR, borderwidth=0)
style.configure('TNotebook.Tab', padding=[20, 10])
style.configure('Treeview', rowheight=25, font=('Segoe UI', 10))
style.configure('Treeview.Heading', font=('Segoe UI', 11, 'bold'))

# Основной интерфейс с вкладками
main_frame = tk.Frame(root, bg=BG_COLOR)
main_frame.pack(fill="both", expand=True)

notebook = ttk.Notebook(main_frame)
notebook.pack(fill="both", expand=True, padx=5, pady=5)

# Вкладка синтаксического анализа
syntax_frame = tk.Frame(notebook, bg=BG_COLOR)
notebook.add(syntax_frame, text="📝 Лексический и Синтаксический анализ")

# Вкладка триад
triads_frame = tk.Frame(notebook, bg=BG_COLOR)
notebook.add(triads_frame, text="⚙️ Триады")

# ===== ВКЛАДКА СИНТАКСИЧЕСКОГО АНАЛИЗА =====

# Левый фрейм для выбора файла и отображения его содержимого
left_frame = tk.Frame(syntax_frame, bg=PANEL_COLOR, relief=tk.FLAT, bd=0)
left_frame.pack(side="left", fill="both", expand=True, padx=5, pady=5)

# Header для левой панели
left_header = tk.Frame(left_frame, bg=HEADER_COLOR, height=50)
left_header.pack(fill="x", padx=0, pady=0)
left_header_label = tk.Label(left_header, text="📂 Исходный файл", bg=HEADER_COLOR, 
                              fg="white", font=('Segoe UI', 12, 'bold'), pady=10)
left_header_label.pack(fill="x")

# Кнопка для выбора файла
select_file_button = tk.Button(left_frame, text="🔍 Выбрать файл для анализа", 
                               command=open_file_and_analyze, bg=BUTTON_COLOR, fg="white",
                               font=('Segoe UI', 11, 'bold'), relief=tk.FLAT, cursor="hand2",
                               padx=15, pady=10)
select_file_button.pack(pady=12, padx=10, fill="x")

# Поле для отображения содержимого файла
file_content_label = tk.Label(left_frame, text="Содержимое файла:", 
                              bg=PANEL_COLOR, fg=TEXT_COLOR, font=('Segoe UI', 10, 'bold'))
file_content_label.pack(anchor="w", padx=10, pady=(5, 3))
file_content_text = scrolledtext.ScrolledText(left_frame, wrap=tk.WORD, width=40, height=20,
                                              font=('Consolas', 10), bg="#fafafa", fg=TEXT_COLOR,
                                              relief=tk.FLAT, bd=1)
file_content_text.pack(pady=5, padx=10, fill="both", expand=True)

# Средний фрейм для таблицы лексем
middle_frame = tk.Frame(syntax_frame, bg=PANEL_COLOR, relief=tk.FLAT, bd=0)
middle_frame.pack(side="left", fill="both", expand=True, padx=5, pady=5)

# Header для средней панели
middle_header = tk.Frame(middle_frame, bg=ACCENT_COLOR, height=50)
middle_header.pack(fill="x", padx=0, pady=0)
middle_header_label = tk.Label(middle_header, text="🔤 Результаты лексического анализа", 
                               bg=ACCENT_COLOR, fg="white", font=('Segoe UI', 12, 'bold'), pady=10)
middle_header_label.pack(fill="x")

# Таблица для отображения результата анализа
columns = ("№", "Тип", "Значение")
result_table = ttk.Treeview(middle_frame, columns=columns, show="headings", height=20)
result_table.heading("№", text="№")
result_table.heading("Тип", text="Тип токена")
result_table.heading("Значение", text="Значение")
result_table.column("№", width=40, anchor="center")
result_table.column("Тип", width=120, anchor="w")
result_table.column("Значение", width=140, anchor="w")

# Прокрутка для таблицы
scrollbar = ttk.Scrollbar(middle_frame, orient="vertical", command=result_table.yview)
result_table.configure(yscroll=scrollbar.set)
scrollbar.pack(side="right", fill="y")
result_table.pack(pady=10, padx=10, fill="both", expand=True)

# Правый фрейм для дерева синтаксического разбора
right_frame = tk.Frame(syntax_frame, bg=PANEL_COLOR, relief=tk.FLAT, bd=0)
right_frame.pack(side="right", fill="both", expand=True, padx=5, pady=5)

# Header для правой панели
right_header = tk.Frame(right_frame, bg="#27ae60", height=50)
right_header.pack(fill="x", padx=0, pady=0)
right_header_label = tk.Label(right_header, text="🌳 Дерево синтаксического разбора", 
                              bg="#27ae60", fg="white", font=('Segoe UI', 12, 'bold'), pady=10)
right_header_label.pack(fill="x")

# Поле для отображения дерева разбора
parse_tree_text = scrolledtext.ScrolledText(right_frame, wrap=tk.WORD, width=40, height=20,
                                            font=('Consolas', 10), bg="#fafafa", fg=TEXT_COLOR,
                                            relief=tk.FLAT, bd=1)
parse_tree_text.pack(pady=10, padx=10, fill="both", expand=True)

# ===== ВКЛАДКА ТРИАД =====

# Левый фрейм для триад
triads_original_frame = tk.Frame(triads_frame, bg=PANEL_COLOR, relief=tk.FLAT, bd=0)
triads_original_frame.pack(side="left", fill="both", expand=True, padx=5, pady=5)

# Header для исходных триад
triads_orig_header = tk.Frame(triads_original_frame, bg="#9b59b6", height=50)
triads_orig_header.pack(fill="x", padx=0, pady=0)
triads_orig_header_label = tk.Label(triads_orig_header, text="⚡ Исходные триады", 
                                    bg="#9b59b6", fg="white", font=('Segoe UI', 12, 'bold'), pady=10)
triads_orig_header_label.pack(fill="x")

# Исходные триады
triads_original_text = scrolledtext.ScrolledText(triads_original_frame, wrap=tk.WORD, height=25,
                                                 font=('Consolas', 10), bg="#fafafa", fg=TEXT_COLOR,
                                                 relief=tk.FLAT, bd=1)
triads_original_text.pack(pady=10, padx=10, fill="both", expand=True)

# Правый фрейм для триад после оптимизации
triads_cleaned_frame = tk.Frame(triads_frame, bg=PANEL_COLOR, relief=tk.FLAT, bd=0)
triads_cleaned_frame.pack(side="left", fill="both", expand=True, padx=5, pady=5)

# Header для очищенных триад
triads_clean_header = tk.Frame(triads_cleaned_frame, bg="#16a085", height=50)
triads_clean_header.pack(fill="x", padx=0, pady=0)
triads_clean_header_label = tk.Label(triads_clean_header, text="✨ Триады после оптимизации", 
                                     bg="#16a085", fg="white", font=('Segoe UI', 12, 'bold'), pady=10)
triads_clean_header_label.pack(fill="x")

# Очищенные триады
triads_cleaned_text = scrolledtext.ScrolledText(triads_cleaned_frame, wrap=tk.WORD, height=25,
                                                font=('Consolas', 10), bg="#fafafa", fg=TEXT_COLOR,
                                                relief=tk.FLAT, bd=1)
triads_cleaned_text.pack(pady=10, padx=10, fill="both", expand=True)

# Запуск интерфейса
root.mainloop()

import traceback
import sys

print("Python версия:", sys.version)
print("Рабочая директория:", sys.path)

try:
    print("Импортирую tkinter...")
    import tkinter as tk
    print("✓ tkinter импортирован успешно")
except Exception as e:
    print("✗ Ошибка при импорте tkinter:")
    traceback.print_exc()

try:
    print("\nПопытка запустить main.py...")
    exec(open("main.py").read())
except Exception as e:
    print("✗ Ошибка при запуске main.py:")
    traceback.print_exc()

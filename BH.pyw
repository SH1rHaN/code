# -*- coding: utf-8 -*-
"""
Помощник по экзаменационным билетам (1–25, задания 1–3):
1. Нажмите Ctrl + Alt + H — в правом нижнем углу появится окно ввода.
2. Введите номер билета и задания (например: 1.1, 14-3 или 25 2) и нажмите Enter.
3. Код мгновенно скопируется в буфер обмена, а окно скроется.
4. Нажмите Ctrl + V в редакторе (IDLE, PyCharm, VS Code).
5. Нажмите Ctrl + Alt + Q — чтобы полностью выгрузить скрипт из памяти.
"""
import tkinter as tk
import threading
import ctypes
from ctypes import wintypes
import sys
import re

kernel32 = ctypes.windll.kernel32
mutex = kernel32.CreateMutexW(None, False, "ExamTickets25_Stealth_Mutex_v3")
if kernel32.GetLastError() == 183:
    sys.exit(0)

GUI_POWER = """import tkinter as tk

def calc():
    try:
        num = float(entry_num.get())
        pw = float(entry_pw.get())
        res_var.set(str(num ** pw))
    except ValueError:
        res_var.set("Ошибка ввода")

root = tk.Tk()
root.title("Возведение числа в указанную степень")
root.configure(bg="#9bbb59")
root.geometry("360x220")

tk.Label(root, text="Введите число", bg="#0000cc", fg="white", font=("Arial", 10, "bold"), width=16, anchor="w").grid(row=0, column=0, padx=10, pady=10)
entry_num = tk.Entry(root, width=20)
entry_num.grid(row=0, column=1, padx=10, pady=10)

tk.Label(root, text="Введите степень", bg="#0000cc", fg="white", font=("Arial", 10, "bold"), width=16, anchor="w").grid(row=1, column=0, padx=10, pady=5)
entry_pw = tk.Entry(root, width=20)
entry_pw.grid(row=1, column=1, padx=10, pady=5)

tk.Button(root, text="выполнить", command=calc, width=18).grid(row=2, column=1, pady=12)

res_var = tk.StringVar()
tk.Entry(root, textvariable=res_var, width=25).grid(row=3, column=0, columnspan=2, pady=5)

root.mainloop()"""

GUI_CONVERTER = """import tkinter as tk

def convert():
    try:
        rate = float(entry_rate.get())
        rub = float(entry_rub.get())
        res_label.config(text=f"Результат: {rub / rate:.2f} $")
    except (ValueError, ZeroDivisionError):
        res_label.config(text="Ошибка ввода")

root = tk.Tk()
root.title("Конвертор")
root.configure(bg="#9bbb59")
root.geometry("360x210")

tk.Label(root, text="Введите курс", bg="#0000cc", fg="white", font=("Arial", 10, "bold"), width=20, anchor="w").grid(row=0, column=0, padx=10, pady=12)
entry_rate = tk.Entry(root, width=20)
entry_rate.grid(row=0, column=1, padx=10, pady=12)

tk.Label(root, text="Введите цену в рублях", bg="#0000cc", fg="white", font=("Arial", 10, "bold"), width=20, anchor="w").grid(row=1, column=0, padx=10, pady=8)
entry_rub = tk.Entry(root, width=20)
entry_rub.grid(row=1, column=1, padx=10, pady=8)

tk.Button(root, text="вычислить", command=convert, width=16).grid(row=2, column=1, pady=10)
res_label = tk.Label(root, text="", bg="#9bbb59", font=("Arial", 11, "bold"))
res_label.grid(row=3, column=0, columnspan=2, pady=5)

root.mainloop()"""

GUI_SALARY = """import tkinter as tk

def calc_salary():
    try:
        oklad = float(e_oklad.get())
        work_days = float(e_work.get())
        fact_days = float(e_fact.get())
        salary = oklad / work_days * fact_days
        lbl_res.config(text=f"Зарплата: {salary:.2f} руб.")
    except (ValueError, ZeroDivisionError):
        lbl_res.config(text="Ошибка ввода")

root = tk.Tk()
root.title("Расчет заработной платы")
root.geometry("350x220")

tk.Label(root, text="Месячный оклад:").grid(row=0, column=0, sticky="e", padx=8, pady=6)
e_oklad = tk.Entry(root, width=15)
e_oklad.grid(row=0, column=1, pady=6)
tk.Label(root, text="руб.").grid(row=0, column=2, sticky="w")

tk.Label(root, text="Рабочих дней в месяце:").grid(row=1, column=0, sticky="e", padx=8, pady=6)
e_work = tk.Entry(root, width=15)
e_work.grid(row=1, column=1, pady=6)

tk.Label(root, text="Количество отработанных дней:").grid(row=2, column=0, sticky="e", padx=8, pady=6)
e_fact = tk.Entry(root, width=15)
e_fact.grid(row=2, column=1, pady=6)

tk.Button(root, text="Рассчитать зарплату", bg="#ffa500", fg="white", font=("Arial", 10, "bold"), command=calc_salary).grid(row=3, column=0, columnspan=3, pady=12)
lbl_res = tk.Label(root, text="", font=("Arial", 11, "bold"))
lbl_res.grid(row=4, column=0, columnspan=3)

root.mainloop()"""

GUI_CALC = """import tkinter as tk

def operate(op):
    try:
        a = float(e1.get())
        b = float(e2.get())
        if op == "+":
            res = a + b
        elif op == "-":
            res = a - b
        elif op == "*":
            res = a * b
        elif op == "/":
            res = "Деление на 0" if b == 0 else a / b
        lbl_res.config(text=str(res))
    except ValueError:
        lbl_res.config(text="Ошибка")

root = tk.Tk()
root.title("Простой калькулятор")
root.configure(bg="#5b9bd5")
root.geometry("330x220")

tk.Label(root, text="Введите число", bg="#5b9bd5", font=("Arial", 10, "bold")).grid(row=0, column=0, columnspan=2, padx=10, pady=10, sticky="w")
e1 = tk.Entry(root, width=18)
e1.grid(row=0, column=2, columnspan=2, padx=10, pady=10)

tk.Label(root, text="Введите число", bg="#5b9bd5", font=("Arial", 10, "bold")).grid(row=1, column=0, columnspan=2, padx=10, pady=8, sticky="w")
e2 = tk.Entry(root, width=18)
e2.grid(row=1, column=2, columnspan=2, padx=10, pady=8)

for idx, op in enumerate(["+", "-", "*", "/"]):
    tk.Button(root, text=op, bg="#ed7d31", fg="white", font=("Arial", 11, "bold"), width=4, command=lambda o=op: operate(o)).grid(row=2, column=idx, padx=8, pady=12)

lbl_res = tk.Label(root, text="", bg="#5b9bd5", font=("Arial", 12, "bold"), relief="groove", width=16)
lbl_res.grid(row=3, column=0, columnspan=4, pady=5)

root.mainloop()"""

GUI_PIZZA = """import tkinter as tk

def calc_order():
    try:
        name = e_name.get().strip() or "Клиент"
        count = int(e_count.get())
        total = count * 400
        if var_pack.get():
            total += 100
        if var_deliv.get():
            total += 200
        res_var.set(f"{name}: {total} руб.")
    except ValueError:
        res_var.set("Ошибка ввода")

root = tk.Tk()
root.title("Расчет стоимости")
root.configure(bg="#9bbb59")
root.geometry("390x250")

tk.Label(root, text="Введите ваше имя", bg="#8db4e2", width=25, anchor="w").grid(row=0, column=0, padx=10, pady=8)
e_name = tk.Entry(root, width=20)
e_name.grid(row=0, column=1, padx=10, pady=8)

tk.Label(root, text="Количество пиццы (цена за 1\nпиццу- 400руб.)", bg="#8db4e2", width=25, anchor="w", justify="left").grid(row=1, column=0, padx=10, pady=8)
e_count = tk.Entry(root, width=20)
e_count.grid(row=1, column=1, padx=10, pady=8)

var_pack = tk.IntVar()
var_deliv = tk.IntVar()
tk.Checkbutton(root, text="упаковка (100руб.)", variable=var_pack, bg="white", width=22, anchor="w").grid(row=2, column=0, padx=10, pady=4, sticky="w")
tk.Checkbutton(root, text="доставка (200руб.)", variable=var_deliv, bg="white", width=22, anchor="w").grid(row=3, column=0, padx=10, pady=4, sticky="w")

res_var = tk.StringVar()
tk.Entry(root, textvariable=res_var, bg="#8db4e2", width=25, font=("Arial", 10, "bold")).grid(row=4, column=0, padx=10, pady=12)
tk.Button(root, text="Итоговая сумма", bg="#4f81bd", fg="white", font=("Arial", 10, "bold"), command=calc_order).grid(row=4, column=1, padx=10, pady=12)

root.mainloop()"""

GUI_WINDOW = """import tkinter as tk

def calc_window():
    try:
        w = float(e_w.get())
        h = float(e_h.get())
        total = w * h * 2000
        if var_sill.get():
            total += 3000
        if var_net.get():
            total += 1000
        lbl_res.config(text=f"Итого: {total:.2f} руб.")
    except ValueError:
        lbl_res.config(text="Ошибка ввода")

root = tk.Tk()
root.title("Расчёт стоимости окна")
root.configure(bg="#9bbb59")
root.geometry("380x230")

tk.Label(root, text="Введите ширину окна", bg="#0000cc", fg="white", font=("Arial", 10, "bold"), width=20, anchor="w").grid(row=0, column=0, padx=10, pady=8)
e_w = tk.Entry(root, width=20)
e_w.grid(row=0, column=1, padx=10, pady=8)

tk.Label(root, text="Введите длину окна", bg="#0000cc", fg="white", font=("Arial", 10, "bold"), width=20, anchor="w").grid(row=1, column=0, padx=10, pady=8)
e_h = tk.Entry(root, width=20)
e_h.grid(row=1, column=1, padx=10, pady=8)

var_sill = tk.IntVar()
var_net = tk.IntVar()
tk.Checkbutton(root, text="Подоконник", variable=var_sill, bg="white", width=22, anchor="w").grid(row=2, column=0, padx=10, pady=4, sticky="w")
tk.Checkbutton(root, text="Москитная сетка", variable=var_net, bg="white", width=22, anchor="w").grid(row=3, column=0, padx=10, pady=4, sticky="w")

tk.Button(root, text="вычислить", command=calc_window, width=15).grid(row=4, column=1, pady=10)
lbl_res = tk.Label(root, text="", bg="#9bbb59", font=("Arial", 11, "bold"))
lbl_res.grid(row=4, column=0, padx=10)

root.mainloop()"""

GUI_COUNT_DIGITS = """import tkinter as tk

def count_digits():
    s = entry.get()
    cnt = sum(ch.isdigit() for ch in s)
    lbl_res.config(text=f"Количество цифр: {cnt}")

root = tk.Tk()
root.title("Подсчет количества цифр в строке")
root.configure(bg="#9bbb59")
root.geometry("360x180")

tk.Label(root, text="Введите строку с числами", bg="#9bbb59", fg="white", font=("Arial", 11, "bold")).pack(pady=(15, 5))
entry = tk.Entry(root, width=35)
entry.pack(pady=5)

tk.Button(root, text="Подсчитать", command=count_digits, width=18).pack(pady=10)
lbl_res = tk.Label(root, text="", bg="#9bbb59", font=("Arial", 11, "bold"))
lbl_res.pack()

root.mainloop()"""

GUI_COUNT_CHAR = """import tkinter as tk

def count_char():
    s = e_str.get()
    ch = e_ch.get()
    if not ch or ch not in s:
        lbl_res.config(text="Нет")
    else:
        lbl_res.config(text=f"Количество: {s.count(ch)}")

root = tk.Tk()
root.title("Подсчет количества указанного символа в данной строке")
root.configure(bg="#9bbb59")
root.geometry("380x200")

tk.Label(root, text="Введите строку", bg="#0000cc", fg="white", font=("Arial", 10, "bold"), width=16, anchor="w").grid(row=0, column=0, padx=10, pady=10)
e_str = tk.Entry(root, width=22)
e_str.grid(row=0, column=1, padx=10, pady=10)

tk.Label(root, text="Введите символ", bg="#0000cc", fg="white", font=("Arial", 10, "bold"), width=16, anchor="w").grid(row=1, column=0, padx=10, pady=8)
e_ch = tk.Entry(root, width=22)
e_ch.grid(row=1, column=1, padx=10, pady=8)

tk.Button(root, text="Подсчет", command=count_char, width=16).grid(row=2, column=1, pady=10)
lbl_res = tk.Label(root, text="", bg="#9bbb59", font=("Arial", 11, "bold"))
lbl_res.grid(row=3, column=0, columnspan=2)

root.mainloop()"""

GUI_TEST_2Q = """import tkinter as tk

def check_test():
    score = 0
    if e_ans.get().strip() == "input":
        score += 5
    if not v_if.get() and v_for.get() and v_while.get():
        score += 5
    res_var.set(f"Баллы: {score}")

root = tk.Tk()
root.title("Тестирование (за каждый правильный ответ 5 баллов)")
root.configure(bg="#9bbb59")
root.geometry("380x310")

tk.Label(root, text="Оператор ввода в Python? (ответ надо\nввести маленькими буквами)", bg="#0000cc", fg="white", font=("Arial", 9, "bold"), justify="left").pack(anchor="w", padx=12, pady=(10, 4))
e_ans = tk.Entry(root, width=35)
e_ans.pack(anchor="w", padx=12, pady=4)

tk.Label(root, text="Выберите операторы цикла?", bg="#0000cc", fg="white", font=("Arial", 9, "bold")).pack(anchor="w", padx=12, pady=(10, 4))
v_if, v_for, v_while = tk.IntVar(), tk.IntVar(), tk.IntVar()
tk.Checkbutton(root, text="if", variable=v_if, bg="white", width=22, anchor="w").pack(anchor="w", padx=12, pady=2)
tk.Checkbutton(root, text="for", variable=v_for, bg="white", width=22, anchor="w").pack(anchor="w", padx=12, pady=2)
tk.Checkbutton(root, text="while", variable=v_while, bg="white", width=22, anchor="w").pack(anchor="w", padx=12, pady=2)

tk.Button(root, text="Подсчитать баллы", command=check_test, width=18).pack(pady=10)
res_var = tk.StringVar()
tk.Entry(root, textvariable=res_var, width=25).pack(anchor="w", padx=12)

root.mainloop()"""

GUI_TEST_3OPT = """import tkinter as tk

def check():
    score = v1.get() + v2.get() - v3.get()
    if score < 0:
        score = 0
    lbl_res.config(text=f"Набрано баллов: {score}")

root = tk.Tk()
root.title("Тестирование")
root.geometry("340x210")

tk.Label(root, text="Выберите изменяемые типы данных в Python:", font=("Arial", 10, "bold")).pack(anchor="w", padx=12, pady=8)
v1, v2, v3 = tk.IntVar(), tk.IntVar(), tk.IntVar()
tk.Checkbutton(root, text="list (список)", variable=v1).pack(anchor="w", padx=15)
tk.Checkbutton(root, text="dict (словарь)", variable=v2).pack(anchor="w", padx=15)
tk.Checkbutton(root, text="tuple (кортеж)", variable=v3).pack(anchor="w", padx=15)

tk.Button(root, text="Проверить", command=check).pack(anchor="w", padx=15, pady=10)
lbl_res = tk.Label(root, text="", font=("Arial", 10, "bold"))
lbl_res.pack(anchor="w", padx=15)

root.mainloop()"""

SOLUTIONS = {
    "1.1": 'import math\na = int(input("a = "))\nb = int(input("b = "))\nc = int(input("c = "))\np = (a + b + c) / 2\ns = math.sqrt(p * (p - a) * (p - b) * (p - c))\nprint("Площадь S =", s)',
    "1.2": 'import random\nn = int(input("Размерность матрицы n: "))\nmatrix = [[random.randint(1, 100) for _ in range(n)] for _ in range(n)]\nfor i in range(n):\n    matrix[i][i] = 7\nfor row in matrix:\n    print(*row)',
    "1.3": GUI_POWER,
    "2.1": 'a = float(input("a = "))\nb = float(input("b = "))\nprint("Площадь S =", a * b)\nprint("Периметр P =", 2 * (a + b))',
    "2.2": 'import random\nn = int(input("Размерность матрицы n: "))\nmatrix = [[random.randint(1, 100) for _ in range(n)] for _ in range(n)]\neven_count = 0\nfor row in matrix:\n    print(*row)\n    even_count += sum(1 for x in row if x % 2 == 0)\nprint("Количество четных элементов:", even_count)',
    "2.3": GUI_CONVERTER,
    "3.1": 'n = int(input("Введите двузначное число - "))\nprint("Сумма цифр -", abs(n) // 10 + abs(n) % 10)',
    "3.2": 'import random\nn = int(input("Введите количество элементов списка "))\narr = [random.randint(1, 100) for _ in range(n)]\nprint(*arr)\nnums = [x for x in arr if x % 7 == 0]\nidxs = [i for i, x in enumerate(arr) if x % 7 == 0]\nprint("Числа, кратные 7:")\nprint(*nums)\nprint("Индексы кратных 7 чисел:")\nprint(*idxs)',
    "3.3": GUI_SALARY,
    "4.1": 'a = int(input("a = "))\nb = int(input("b = "))\nc = int(input("c = "))\nif a + b > c and a + c > b and b + c > a:\n    print("YES")\nelse:\n    print("NO")',
    "4.2": 'import random\nn = int(input("Размерность массива n: "))\narr = [random.randint(1, 50) for _ in range(n)]\nprint("Массив:", arr)\nprint("Максимальный элемент:", max(arr))',
    "4.3": GUI_TEST_2Q,
    "5.1": 'n = int(input("N = "))\ntotal = sum(x for x in range(1, n + 1) if x % 2 == 0)\nprint("Сумма четных:", total)',
    "5.2": 'words = ["Python", "экзамен", "программа", "код"]\ntotal_letters = sum(len(w) for w in words)\nprint("Массив:", words)\nprint("Общее количество букв:", total_letters)',
    "5.3": GUI_CALC,
    "6.1": 'n = int(input("N = "))\ntotal = sum(x ** 2 for x in range(1, n + 1) if x % 5 == 0)\nprint("Сумма квадратов:", total)',
    "6.2": 'salary = float(input("Введите свою зарплату: "))\nif salary <= 6000:\n    rate = 0.10\nelif salary <= 10000:\n    rate = 0.15\nelif salary <= 15000:\n    rate = 0.17\nelse:\n    rate = 0.20\ntax = salary * rate\nprint(f"Налог: {tax:.2f} рублей")\nprint(f"Зарплата с вычетом налога: {salary - tax:.2f} рублей")',
    "6.3": GUI_TEST_3OPT,
    "7.1": 'n = abs(int(input("Введите трехзначное число: ")))\ns = n // 100 + (n // 10) % 10 + n % 10\nprint("Да" if 10 <= s <= 99 else "Нет")',
    "7.2": 'import random\nn = int(input("Размерность массива n: "))\narr = [random.randint(1, 100) for _ in range(n)]\nprint("Исходный массив:", arr)\nprint("Минимальный элемент:", min(arr))',
    "7.3": GUI_PIZZA,
    "8.1": 'x = float(input("X = "))\ny = float(input("Y = "))\nif x > 0 and y > 0:\n    print("1 четверть")\nelif x < 0 and y > 0:\n    print("2 четверть")\nelif x < 0 and y < 0:\n    print("3 четверть")\nelif x > 0 and y < 0:\n    print("4 четверть")\nelse:\n    print("Точка лежит на оси координат")',
    "8.2": 'import random\nn = int(input("Размерность массива n: "))\narr = [random.randint(1, 10) for _ in range(n)]\nprint("Массив:", arr)\nprint("Сумма четных элементов:", sum(x for x in arr if x % 2 == 0))',
    "8.3": GUI_WINDOW,
    "9.1": 'nums = [x for x in range(10, 100) if x % 10 in (2, 6)]\nprint(*nums)',
    "9.2": 'import random\nn = int(input("Введите количество строк и столбцов матрицы "))\nmatrix = [[random.randint(1, 100) for _ in range(n)] for _ in range(n)]\nprint("Сформированная матрица:")\nfor row in matrix:\n    print(*row)\nprint("Элементы главной диагонали:")\nprint(*[matrix[i][i] for i in range(n)])',
    "9.3": GUI_COUNT_DIGITS,
    "10.1": 'a = int(input("a = "))\nb = int(input("b = "))\nc = int(input("c = "))\nnums = [x for x in range(a, b + 1) if x % c == 0]\nprint("Количество:", len(nums))\nprint("Числа:", *nums)',
    "10.2": 'n = int(input("Введите число "))\nfor i in range(1, 10):\n    print(f"{i} x {n} = {i * n}")',
    "10.3": """import tkinter as tk
from tkinter import ttk

def calc_ticket():
    try:
        days = int(e_days.get())
        pass_cnt = int(e_pass.get())
        prices = {"Дербент(2000руб.)": 2000, "Грозный(5000руб.)": 5000, "Хунзах(3000руб.)": 3000}
        loc_price = prices[combo.get()]
        total = loc_price * pass_cnt * days
        if var_lunch.get():
            total += 2000
        if var_guide.get():
            total += 1000
        lbl_res.config(text=f"{total} руб")
    except ValueError:
        lbl_res.config(text="Ошибка")

root = tk.Tk()
root.title("заказать билет")
root.configure(bg="#70e050")
root.geometry("410x280")

tk.Label(root, text="заказать билет", bg="#70e050", font=("Arial", 12, "bold")).grid(row=0, column=0, columnspan=2, pady=8)

tk.Label(root, text="Длительность поездки (в днях)", bg="#70e050", font=("Arial", 9, "bold")).grid(row=1, column=0, sticky="w", padx=10, pady=4)
e_days = tk.Entry(root, width=18)
e_days.grid(row=1, column=1, padx=10, pady=4)

tk.Label(root, text="Количество пассажиров", bg="#70e050", font=("Arial", 9, "bold")).grid(row=2, column=0, sticky="w", padx=10, pady=4)
e_pass = tk.Entry(root, width=18)
e_pass.grid(row=2, column=1, padx=10, pady=4)

var_lunch = tk.IntVar()
var_guide = tk.IntVar()
tk.Checkbutton(root, text="Обед(+2000руб.)", variable=var_lunch, bg="#70e050", font=("Arial", 9, "bold")).grid(row=3, column=0, sticky="w", padx=10)
tk.Checkbutton(root, text="Гид(+1000руб.)", variable=var_guide, bg="#70e050", font=("Arial", 9, "bold")).grid(row=4, column=0, sticky="w", padx=10)

tk.Label(root, text="Локация поездки(цена за 1 пассажира):", bg="#70e050", font=("Arial", 9, "bold")).grid(row=5, column=0, sticky="w", padx=10, pady=6)
combo = ttk.Combobox(root, values=["Дербент(2000руб.)", "Грозный(5000руб.)", "Хунзах(3000руб.)"], state="readonly", width=18)
combo.current(0)
combo.grid(row=5, column=1, padx=10, pady=6)

tk.Button(root, text="Рассчитать", bg="red", fg="black", font=("Arial", 9, "bold"), command=calc_ticket).grid(row=6, column=1, pady=8)
lbl_res = tk.Label(root, text="0 руб", bg="red", fg="black", font=("Arial", 10, "bold"), width=14)
lbl_res.grid(row=7, column=0, sticky="w", padx=10)

root.mainloop()""",
    "11.1": 'import math\nn = int(input("n = "))\nprint(f"{n}! = {math.factorial(n)}")',
    "11.2": 'import random\nn = int(input("Размерность массива n: "))\narr = [random.randint(1, 100) for _ in range(n)]\nprint("Массив:", arr)\nfor i, x in enumerate(arr):\n    if x % 5 == 0:\n        print(f"Элемент: {x}, индекс: {i}")',
    "11.3": GUI_PIZZA,
    "12.1": 'h = int(input("Введите текущий час (0-23): "))\nif 4 <= h < 10:\n    print("доброе утро")\nelif 10 <= h < 16:\n    print("добрый день")\nelif 16 <= h < 21:\n    print("добрый вечер")\nelif (21 <= h <= 23) or (0 <= h < 3):\n    print("доброй ночи")\nelse:\n    print("Некорректный час")',
    "12.2": 'import random\nn = int(input("Строк n: "))\nm = int(input("Столбцов m: "))\nmatrix = [[random.randint(1, 10) for _ in range(m)] for _ in range(n)]\nprod = 1\nhas_even = False\nfor row in matrix:\n    print(*row)\n    for x in row:\n        if x % 2 == 0:\n            prod *= x\n            has_even = True\nprint("Произведение четных:", prod if has_even else 0)',
    "12.3": GUI_COUNT_CHAR,
    "13.1": 'm1 = int(input("Математика: "))\nm2 = int(input("Русский язык: "))\nm3 = int(input("Информатика: "))\navg = (m1 + m2 + m3) / 3\nif m1 > 2 and m2 > 2 and m3 > 2 and avg >= 4.5:\n    stip = 5000\nelif m1 > 2 and m2 > 2 and m3 > 2 and avg >= 4:\n    stip = 2500\nelse:\n    stip = 0\nprint("Средний балл:", round(avg, 2))\nprint("Стипендия:", stip, "рублей")',
    "13.2": 'import random\nn = int(input("Размерность массива n: "))\narr = [random.randint(1, 100) for _ in range(n)]\nprint("Массив:", arr)\nprint("Среднее значение:", sum(arr) / n)',
    "13.3": GUI_WINDOW,
    "14.1": 'a = float(input("Введите первое число: "))\nb = float(input("Введите второе число: "))\nop = input("Введите математическую операцию: ")\nif op == "+":\n    print("Результат:", a + b)\nelif op == "-":\n    print("Результат:", a - b)\nelif op == "*":\n    print("Результат:", a * b)\nelif op == "/":\n    print("Результат:", a / b if b != 0 else "Деление на ноль")\nelse:\n    print("Неизвестная операция")',
    "14.2": 'import random\nn = int(input("Строк n: "))\nm = int(input("Столбцов m: "))\nmatrix = [[random.randint(1, 100) for _ in range(m)] for _ in range(n)]\ncnt = 0\nfor row in matrix:\n    print(*row)\n    cnt += sum(1 for x in row if x % 2 == 0)\nprint("Количество четных элементов:", cnt)',
    "14.3": GUI_SALARY,
    "15.1": 's = input("Введите строку: ")\nprint("Количество цифр:", sum(ch.isdigit() for ch in s))',
    "15.2": 'import random\nn = int(input("Размерность массива n: "))\narr = [random.randint(1, 50) for _ in range(n)]\nprint("Массив:", arr)\nres = [x for x in arr if x % 7 == 0 and x % 3 != 0]\nprint("Кратные 7 и некратные 3:", res)',
    "15.3": """import tkinter as tk
from tkinter import ttk

def calc():
    try:
        oklad = float(e_oklad.get())
        w_days = float(e_wdays.get())
        f_days = float(e_fdays.get())
        total = oklad / w_days * f_days
        if var_harm.get():
            total += 1000
        if var_cur.get():
            total += 5000
        prem = int(combo.get().replace("руб", ""))
        total += prem
        lbl_res.config(text=f"{total:.0f}руб")
    except (ValueError, ZeroDivisionError):
        lbl_res.config(text="Ошибка")

root = tk.Tk()
root.title("Подсчет зарплаты")
root.configure(bg="#70e050")
root.geometry("390x270")

tk.Label(root, text="Оклад", bg="#70e050", font=("Arial", 9, "bold")).grid(row=0, column=0, sticky="w", padx=10, pady=4)
e_oklad = tk.Entry(root, width=20)
e_oklad.grid(row=0, column=1, padx=10, pady=4)

tk.Label(root, text="Рабочие дни", bg="#70e050", font=("Arial", 9, "bold")).grid(row=1, column=0, sticky="w", padx=10, pady=4)
e_wdays = tk.Entry(root, width=20)
e_wdays.grid(row=1, column=1, padx=10, pady=4)

tk.Label(root, text="Отработано дней", bg="#70e050", font=("Arial", 9, "bold")).grid(row=2, column=0, sticky="w", padx=10, pady=4)
e_fdays = tk.Entry(root, width=20)
e_fdays.grid(row=2, column=1, padx=10, pady=4)

var_harm = tk.IntVar()
var_cur = tk.IntVar()
tk.Checkbutton(root, text="Надбавка за вредность(+1000руб.)", variable=var_harm, bg="#70e050", font=("Arial", 9, "bold")).grid(row=3, column=0, columnspan=2, sticky="w", padx=10)
tk.Checkbutton(root, text="Куратор(+5000руб.)", variable=var_cur, bg="#70e050", font=("Arial", 9, "bold")).grid(row=4, column=0, columnspan=2, sticky="w", padx=10)

tk.Label(root, text="Сумма премии:", bg="#70e050", font=("Arial", 9, "bold")).grid(row=5, column=0, sticky="w", padx=10, pady=6)
combo = ttk.Combobox(root, values=["2000руб", "3000руб", "4000руб"], state="readonly", width=12)
combo.current(0)
combo.grid(row=5, column=1, sticky="w", padx=10, pady=6)

tk.Button(root, text="Рассчитать", bg="red", fg="black", font=("Arial", 9, "bold"), command=calc).grid(row=6, column=1, pady=8)
lbl_res = tk.Label(root, text="0руб", bg="red", fg="black", font=("Arial", 10, "bold"), width=14)
lbl_res.grid(row=7, column=0, sticky="w", padx=10)

root.mainloop()""",
    "16.1": 'amount = float(input("Введите сумму продажи: "))\nif amount <= 8000:\n    disc = 0.07\nelif amount <= 16000:\n    disc = 0.14\nelif amount <= 26000:\n    disc = 0.21\nelse:\n    disc = 0.28\ndisc_sum = amount * disc\nprint("Скидка:", round(disc_sum, 2))\nprint("Сумма с вычетом скидки:", round(amount - disc_sum, 2))',
    "16.2": 'import random\nn = int(input("Строк n: "))\nm = int(input("Столбцов m: "))\nmatrix = [[random.randint(1, 50) for _ in range(m)] for _ in range(n)]\nfor row in matrix:\n    print(*row)\ndiag_sum = sum(matrix[i][i] for i in range(min(n, m)))\nprint("Сумма элементов главной диагонали:", diag_sum)',
    "16.3": """import tkinter as tk

def calc_area():
    try:
        a = float(e_len.get())
        b = float(e_wid.get())
        lbl_res.config(text=f"Площадь: {a * b}")
    except ValueError:
        lbl_res.config(text="Ошибка ввода")

root = tk.Tk()
root.title("Нахождение площади прямоугольника")
root.configure(bg="#5b9bd5")
root.geometry("360x200")

tk.Label(root, text="Введите длину", bg="#00ffff", fg="black", width=16, anchor="w").grid(row=0, column=0, padx=10, pady=12)
e_len = tk.Entry(root, width=20)
e_len.grid(row=0, column=1, padx=10, pady=12)

tk.Label(root, text="Введите ширину", bg="#00ffff", fg="black", width=16, anchor="w").grid(row=1, column=0, padx=10, pady=8)
e_wid = tk.Entry(root, width=20)
e_wid.grid(row=1, column=1, padx=10, pady=8)

tk.Button(root, text="вычислить", command=calc_area, width=16).grid(row=2, column=1, pady=10)
lbl_res = tk.Label(root, text="", bg="#5b9bd5", fg="white", font=("Arial", 11, "bold"))
lbl_res.grid(row=3, column=0, columnspan=2)

root.mainloop()""",
    "17.1": 'n = int(input("Введите количество углов фигуры: "))\nfigures = {3: "треугольник", 4: "четырехугольник", 5: "пятиугольник", 6: "шестиугольник", 7: "семиугольник", 8: "восьмиугольник"}\nif n <= 2:\n    print("Ошибка: число углов должно быть больше 2")\nelif n > 8:\n    print("Вывод: многоугольник")\nelse:\n    print("Вывод:", figures[n])',
    "17.2": 'import random\nn = int(input("Размерность массива n: "))\narr = [random.randint(1, 100) for _ in range(n)]\nprint("Массив:", arr)\ncnt = sum(1 for x in arr if x % 3 == 0 and x % 5 != 0)\nprint("Количество элементов:", cnt)',
    "17.3": """import tkinter as tk

def apply_style():
    entry.config(
        fg="red" if v_red.get() else "black",
        bg="white" if v_white.get() else "#f0f0f0"
    )
    root.config(bg="pink" if v_pink.get() else "#9bbb59")

root = tk.Tk()
root.title("Форматирование")
root.configure(bg="#9bbb59")
root.geometry("360x230")

tk.Label(root, text="Текст для форматирования", bg="#0000cc", fg="white", font=("Arial", 10, "bold")).pack(anchor="w", padx=12, pady=(10, 4))
entry = tk.Entry(root, width=35)
entry.pack(anchor="w", padx=12, pady=4)

v_red, v_pink, v_white = tk.IntVar(), tk.IntVar(), tk.IntVar()
tk.Checkbutton(root, text="цвет текста красный", variable=v_red, bg="white", width=26, anchor="w").pack(anchor="w", padx=12, pady=3)
tk.Checkbutton(root, text="цвет главного окна розовый", variable=v_pink, bg="white", width=26, anchor="w").pack(anchor="w", padx=12, pady=3)
tk.Checkbutton(root, text="заливка строки белым цветом", variable=v_white, bg="white", width=26, anchor="w").pack(anchor="w", padx=12, pady=3)

tk.Button(root, text="применить", command=apply_style, width=15).pack(anchor="e", padx=15, pady=10)

root.mainloop()""",
    "18.1": 'm = int(input("Введите номер месяца (1-12): "))\nif m in (12, 1, 2):\n    print("Зима")\nelif m in (3, 4, 5):\n    print("Весна")\nelif m in (6, 7, 8):\n    print("Лето")\nelif m in (9, 10, 11):\n    print("Осень")\nelse:\n    print("Некорректный номер месяца")',
    "18.2": 'import random\nn = int(input("Строк n: "))\nm = int(input("Столбцов m: "))\nmatrix = [[random.randint(1, 50) for _ in range(m)] for _ in range(n)]\nfor row in matrix:\n    print(*row)\nmin_val = min(min(row) for row in matrix)\nprint("Минимальный элемент:", min_val)',
    "18.3": GUI_WINDOW,
    "19.1": 'word = input("Введите слово: ").lower()\nprint("Палиндром" if word == word[::-1] else "Не палиндром")',
    "19.2": 'import random\nn = int(input("Строк n: "))\nm = int(input("Столбцов m: "))\nmatrix = [[random.randint(1, 100) for _ in range(m)] for _ in range(n)]\nfound = []\nfor row in matrix:\n    print(*row)\n    found.extend(x for x in row if x % 10 == 7)\nprint("Элементы с последней цифрой 7:", found)',
    "19.3": GUI_COUNT_CHAR,
    "20.1": 'n = abs(int(input("Введите трехзначное число: ")))\nd1, d2, d3 = n // 100, (n // 10) % 10, n % 10\nprint("Сумма цифр:", d1 + d2 + d3)\nprint("Произведение цифр:", d1 * d2 * d3)',
    "20.2": 'import random\nn = int(input("Строк n: "))\nm = int(input("Столбцов m: "))\nmatrix = [[random.randint(1, 100) for _ in range(m)] for _ in range(n)]\nfound = []\nfor row in matrix:\n    print(*row)\n    found.extend(x for x in row if x % 10 == 5)\nprint("Элементы с последней цифрой 5:", found)',
    "20.3": """import tkinter as tk

def apply_format():
    entry.config(
        font=("Arial Black", 25) if v_font.get() else ("Arial", 10),
        bd=10 if v_border.get() else 2
    )

root = tk.Tk()
root.title("Форматирование поля для ввода текста")
root.configure(bg="#9bbb59")
root.geometry("420x230")

tk.Label(root, text="Введите текст", bg="#0000cc", fg="white", font=("Arial", 10, "bold")).pack(anchor="w", padx=12, pady=(10, 4))
entry = tk.Entry(root, width=25)
entry.pack(anchor="w", padx=12, pady=4)

v_font, v_border = tk.IntVar(), tk.IntVar()
tk.Checkbutton(root, text="Увеличить размер текста в поле для ввода: Arial Black, 25", variable=v_font, bg="white", width=48, anchor="w").pack(anchor="w", padx=12, pady=4)
tk.Checkbutton(root, text="Толщина границы поля для ввода 10", variable=v_border, bg="white", width=48, anchor="w").pack(anchor="w", padx=12, pady=4)

tk.Button(root, text="Применить", command=apply_format, width=18).pack(anchor="e", padx=15, pady=10)

root.mainloop()""",
    "21.1": 'lang = ["Java", "TypeScript", "C#", "JavaScript", "Julia"]\nfor item in lang:\n    if item.startswith("J"):\n        print(item)',
    "21.2": 'import random\nn = int(input("Строк n: "))\nm = int(input("Столбцов m: "))\nmatrix = [[random.randint(1, 50) for _ in range(m)] for _ in range(n)]\neven_sum = 0\nfor row in matrix:\n    print(*row)\n    even_sum += sum(x for x in row if x % 2 == 0)\nprint("Сумма четных элементов:", even_sum)',
    "21.3": GUI_CONVERTER,
    "22.1": 'lang = ["Java", "TypeScript", "C#", "JavaScript", "Julia"]\nfor item in lang:\n    if len(item) > 5:\n        print(item)',
    "22.2": 'import random\nn = int(input("Строк n: "))\nm = int(input("Столбцов m: "))\nmatrix = [[random.randint(1, 50) for _ in range(m)] for _ in range(n)]\nprod = 1\nfor i in range(min(n, m)):\n    prod *= matrix[i][i]\nfor row in matrix:\n    print(*row)\nprint("Произведение элементов главной диагонали:", prod)',
    "22.3": GUI_CALC,
    "23.1": 's = input("Введите строку -> ")\nch = input("Введите символ -> ")\nprint("Да" if ch in s else "Нет")',
    "23.2": 'import random\nn = int(input("Введите количество элементов списка "))\narr = [random.randint(1, 50) for _ in range(n)]\nprint(*arr)\nprint("Среднее значение:", sum(arr) / n)',
    "23.3": GUI_POWER,
    "24.1": 's = input("Введите строку: ")\nprint("Количество слов:", len(s.split(" ")))',
    "24.2": 'import random\nn = int(input("Размерность массива n: "))\narr = [random.randint(1, 100) for _ in range(n)]\nprint("Массив:", arr)\nres = [x for x in arr if 10 < x < 50]\nprint("Элементы больше 10, но меньше 50:", res)',
    "24.3": GUI_COUNT_DIGITS,
    "25.1": 's = input("Введите строку: ")\nprint("Количество символов:", len(s))',
    "25.2": 'nums = [x for x in range(10, 100) if x // 10 == x % 10]\nprint(", ".join(map(str, nums)) + ".")',
    "25.3": GUI_TEST_3OPT,
}

class StealthBar:
    def __init__(self, root):
        self.root = root
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        self.root.attributes("-alpha", 0.88)
        self.root.configure(bg="#1e1e2e")

        w, h = 165, 34
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        self.root.geometry(f"{w}x{h}+{sw - w - 15}+{sh - h - 55}")

        self.is_visible = False
        self.root.withdraw()

        frame = tk.Frame(root, bg="#1e1e2e", highlightbackground="#45475a", highlightthickness=1)
        frame.pack(fill="both", expand=True)

        self.lbl = tk.Label(frame, text="Б.З:", bg="#1e1e2e", fg="#a6adc8", font=("Consolas", 10))
        self.lbl.pack(side="left", padx=(8, 2))

        self.var = tk.StringVar()
        self.entry = tk.Entry(
            frame, textvariable=self.var, width=6,
            bg="#313244", fg="#cdd6f4", insertbackground="#cdd6f4",
            relief="flat", font=("Consolas", 11, "bold"), justify="center"
        )
        self.entry.pack(side="left", padx=2, pady=4)
        self.entry.bind("<Return>", self.copy_and_hide)
        self.entry.bind("<Escape>", lambda e: self.hide_bar())

        close_btn = tk.Label(frame, text="×", bg="#1e1e2e", fg="#f38ba8", font=("Arial", 12, "bold"), cursor="hand2")
        close_btn.pack(side="right", padx=(2, 8))
        close_btn.bind("<Button-1>", lambda e: self.quit_app())

        threading.Thread(target=self.listen_hotkeys, daemon=True).start()

    def listen_hotkeys(self):
        user32 = ctypes.windll.user32
        MOD_ALT = 0x0001
        MOD_CONTROL = 0x0002
        MOD_NOREPEAT = 0x4000
        VK_H = 0x48
        VK_Q = 0x51
        WM_HOTKEY = 0x0312

        user32.RegisterHotKey(None, 1, MOD_CONTROL | MOD_ALT | MOD_NOREPEAT, VK_H)
        user32.RegisterHotKey(None, 2, MOD_CONTROL | MOD_ALT | MOD_NOREPEAT, VK_Q)

        msg = wintypes.MSG()
        while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) != 0:
            if msg.message == WM_HOTKEY:
                if msg.wParam == 1:
                    self.root.after(0, self.toggle_bar)
                elif msg.wParam == 2:
                    self.root.after(0, self.quit_app)
            user32.TranslateMessage(ctypes.byref(msg))
            user32.DispatchMessageW(ctypes.byref(msg))

    def toggle_bar(self):
        if self.is_visible:
            self.hide_bar()
        else:
            self.show_bar()

    def show_bar(self):
        self.is_visible = True
        self.var.set("")
        self.lbl.config(text="Б.З:", fg="#a6adc8")
        self.root.deiconify()
        self.root.lift()
        self.entry.focus_force()

    def hide_bar(self):
        self.is_visible = False
        self.root.withdraw()

    def copy_and_hide(self, event=None):
        raw = self.var.get().strip()
        parts = re.split(r"[\.\-\s,/]+", raw)
        if len(parts) != 2:
            self.lbl.config(text="Б.З!", fg="#f38ba8")
            return

        key = f"{parts[0]}.{parts[1]}"
        if key in SOLUTIONS:
            self.root.clipboard_clear()
            self.root.clipboard_append(SOLUTIONS[key])
            self.root.update()
            self.lbl.config(text="OK!", fg="#a6e3a1")
            self.root.after(250, self.hide_bar)
        else:
            self.lbl.config(text="1-25", fg="#f38ba8")

    def quit_app(self):
        self.root.destroy()
        sys.exit(0)

if __name__ == "__main__":
    root = tk.Tk()
    app = StealthBar(root)
    root.mainloop()

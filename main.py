import json
import os
from datetime import datetime

FILE = "todo.json"

def load_tasks():
    if os.path.exists(FILE):
        with open(FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)

def add_task(tasks, text):
    tasks.append({"text": text, "done": False, "added": datetime.now().strftime("%Y-%m-%d %H:%M")})
    save_tasks(tasks)
    print("Додано!")

def show_tasks(tasks):
    if not tasks:
        print("Список порожній.")
        return
    for i, task in enumerate(tasks, 1):
        status = "✓" if task["done"] else " "
        print(f"{i}. [{status}] {task['text']}  ({task['added']})")

def mark_done(tasks, index):
    if 0 < index <= len(tasks):
        tasks[index-1]["done"] = True
        save_tasks(tasks)
        print("Позначено виконаним!")
    else:
        print("Немає такого номера.")

if __name__ == "__main__":
    tasks = load_tasks()
    while True:
        print("\n1. Показати список\n2. Додати задачу\n3. Позначити виконаним\n4. Вихід")
        choice = input("→ ").strip()
        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            text = input("Що зробити? ").strip()
            if text:
                add_task(tasks, text)
        elif choice == "3":
            show_tasks(tasks)
            try:
                num = int(input("Номер задачі: "))
                mark_done(tasks, num)
            except ValueError:
                print("Введи число.")
        elif choice in ("4", "q", "exit"):
            break

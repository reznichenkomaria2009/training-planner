import tkinter as tk
from tkinter import ttk, messagebox
from training_logic import TrainingPlanner

class TrainingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Training Planner - План тренировок")
        self.root.geometry("750x450")

        self.planner = TrainingPlanner()

        # --- Верхняя панель: добавление тренировки ---
        frame_input = tk.LabelFrame(root, text="Добавить тренировку", padx=10, pady=10)
        frame_input.pack(fill="x", padx=10, pady=5)

        tk.Label(frame_input, text="Дата (ГГГГ-ММ-ДД):").grid(row=0, column=0, padx=5)
        self.date_entry = tk.Entry(frame_input, width=12)
        self.date_entry.grid(row=0, column=1, padx=5)
        self.date_entry.insert(0, "2025-05-20")  # пример

        tk.Label(frame_input, text="Тип тренировки:").grid(row=0, column=2, padx=5)
        self.type_combo = ttk.Combobox(frame_input, values=["бег", "плавание", "йога", "велосипед", "силовая"], width=12)
        self.type_combo.grid(row=0, column=3, padx=5)
        self.type_combo.set("бег")

        tk.Label(frame_input, text="Длительность (мин):").grid(row=0, column=4, padx=5)
        self.duration_entry = tk.Entry(frame_input, width=10)
        self.duration_entry.grid(row=0, column=5, padx=5)

        tk.Button(frame_input, text="➕ Добавить тренировку", command=self.add_training, bg="green", fg="white").grid(row=0, column=6, padx=10)

        # --- Средняя панель: фильтры ---
        frame_filters = tk.LabelFrame(root, text="Фильтрация", padx=10, pady=10)
        frame_filters.pack(fill="x", padx=10, pady=5)

        tk.Label(frame_filters, text="Фильтр по типу:").grid(row=0, column=0, padx=5)
        self.filter_type = ttk.Combobox(frame_filters, values=["все", "бег", "плавание", "йога", "велосипед", "силовая"], width=12)
        self.filter_type.set("все")
        self.filter_type.grid(row=0, column=1, padx=5)

        tk.Label(frame_filters, text="Фильтр по дате:").grid(row=0, column=2, padx=5)
        self.filter_date = tk.Entry(frame_filters, width=12)
        self.filter_date.grid(row=0, column=3, padx=5)

        tk.Button(frame_filters, text="🔍 Применить фильтр", command=self.apply_filter, bg="blue", fg="white").grid(row=0, column=4, padx=10)
        tk.Button(frame_filters, text="🔄 Сбросить фильтр", command=self.reset_filter, bg="orange").grid(row=0, column=5, padx=5)

        # --- Таблица с тренировками ---
        columns = ("ID", "Дата", "Тип тренировки", "Длительность (мин)")
        self.tree = ttk.Treeview(root, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)
        self.tree.pack(fill="both", expand=True, padx=10, pady=5)

        # --- Статус и итоги ---
        self.status_label = tk.Label(root, text="Всего тренировок: 0", font=("Arial", 10))
        self.status_label.pack(pady=5)

        self.refresh_table()

    def add_training(self):
        try:
            self.planner.add_training(
                self.date_entry.get(),
                self.type_combo.get(),
                self.duration_entry.get()
            )
            messagebox.showinfo("Успех", "Тренировка добавлена!")
            self.refresh_table()
            # Очистить поле длительности, дату и тип оставить
            self.duration_entry.delete(0, tk.END)
        except ValueError as e:
            messagebox.showerror("Ошибка ввода", str(e))

    def apply_filter(self):
        self.refresh_table()

    def reset_filter(self):
        self.filter_type.set("все")
        self.filter_date.delete(0, tk.END)
        self.refresh_table()

    def refresh_table(self):
        # Очистить таблицу
        for row in self.tree.get_children():
            self.tree.delete(row)

        # Получить данные
        data = self.planner.trainings

        # Применить фильтр по типу
        f_type = self.filter_type.get()
        if f_type != "все":
            data = [t for t in data if t.type == f_type]

        # Применить фильтр по дате
        f_date = self.filter_date.get().strip()
        if f_date:
            data = [t for t in data if t.date == f_date]

        # Заполнить таблицу
        for t in data:
            self.tree.insert("", tk.END, values=(t.id, t.date, t.type, t.duration))

        # Обновить статус
        self.status_label.config(text=f"Всего тренировок: {len(self.planner.trainings)} | Отображено: {len(data)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = TrainingApp(root)
    root.mainloop()
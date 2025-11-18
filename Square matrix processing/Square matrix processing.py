import tkinter as tk
from tkinter import messagebox, filedialog
import random


class MatrixApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Матричные операции - вариант № 7 - выполнил Никита Ефанов - АА-24-08")
        self.root.configure(bg="#f0f0f0")

        # Настройка стилей
        self.style = {
            "font": ("Segoe UI", 10),
            "title_font": ("Segoe UI", 12, "bold"),
            "button_font": ("Segoe UI", 9, "bold"),
            "bg": "#f0f0f0",
            "button_bg": "#4CAF50",
            "button_fg": "white",
            "button_active": "#45a049",
            "frame_bg": "#ffffff",
            "entry_bg": "#ffffff",
            "highlight_color": "#FF5722",
            "main_diag_color": "#2196F3",
            "side_diag_color": "#9C27B0",
            "max_color": "#FF5252",
            "center_color": "#4CAF50"
        }

        # Добавляем текст задачи в начало окна
        self.task_label = tk.Label(
            root,
            text="Дана действительная квадратная матрица порядка N (нечетного) все элементы\n"
                 "которой различны. Найти наибольший элемент среди стоящих на главной и\n"
                 "побочной диагоналях и поменять его местами с элементом, стоящим на\n"
                 "пересечении этих диагоналей.",
            justify="left",
            font=self.style["font"],
            bg=self.style["bg"],
            fg="#333333",
            relief="flat",
            padx=10,
            pady=10
        )
        self.task_label.pack(pady=10, fill="x")

        # Фрейм для управления
        self.control_frame = tk.Frame(root, bg=self.style["bg"])
        self.control_frame.pack(pady=5)

        # Размер матрицы
        self.label_n = tk.Label(self.control_frame,
                                text="Размер матрицы (N - нечетное число):",
                                bg=self.style["bg"],
                                font=self.style["font"])
        self.label_n.grid(row=0, column=0, padx=5)

        self.entry_n = tk.Entry(self.control_frame,
                                font=self.style["font"],
                                bg=self.style["entry_bg"],
                                relief="solid",
                                borderwidth=1)
        self.entry_n.grid(row=0, column=1, padx=5)
        self.entry_n.insert(0, "5")  # Начальное значение - нечетное

        # Кнопки
        self.btn_create_fixed = tk.Button(self.control_frame,
                                          text="Создать фиксированную матрицу",
                                          command=self.sozdat_fiksirovannuyu_matritsu,
                                          font=self.style["button_font"],
                                          bg=self.style["button_bg"],
                                          fg=self.style["button_fg"],
                                          activebackground=self.style["button_active"],
                                          relief="raised",
                                          borderwidth=2,
                                          padx=10,
                                          pady=5)
        self.btn_create_fixed.grid(row=1, column=0, pady=5, padx=5)

        self.btn_create_random = tk.Button(self.control_frame,
                                           text="Создать случайную матрицу",
                                           command=self.sozdat_sluchaynuyu_matritsu,
                                           font=self.style["button_font"],
                                           bg=self.style["button_bg"],
                                           fg=self.style["button_fg"],
                                           activebackground=self.style["button_active"],
                                           relief="raised",
                                           borderwidth=2,
                                           padx=10,
                                           pady=5)
        self.btn_create_random.grid(row=1, column=1, pady=5, padx=5)

        self.btn_process = tk.Button(self.control_frame,
                                     text="Обработать матрицу",
                                     command=self.obrabotat_matritsu,
                                     font=self.style["button_font"],
                                     bg="#FF9800",
                                     fg="white",
                                     activebackground="#FB8C00",
                                     relief="raised",
                                     borderwidth=2,
                                     padx=10,
                                     pady=5)
        self.btn_process.grid(row=2, column=0, pady=5, padx=5)

        self.btn_export = tk.Button(self.control_frame,
                                    text="Экспорт в файл",
                                    command=self.export_to_file,
                                    font=self.style["button_font"],
                                    bg="#607D8B",
                                    fg="white",
                                    activebackground="#455A64",
                                    relief="raised",
                                    borderwidth=2,
                                    padx=10,
                                    pady=5)
        self.btn_export.grid(row=2, column=1, pady=5, padx=5)

        # Фреймы для отображения
        self.frame_original = tk.LabelFrame(root,
                                            text="Исходная матрица",
                                            font=self.style["title_font"],
                                            bg=self.style["frame_bg"],
                                            relief="groove",
                                            borderwidth=2)
        self.frame_original.pack(pady=10, padx=10, fill="both", expand=True)

        self.frame_info = tk.LabelFrame(root,
                                        text="Информация о диагоналях",
                                        font=self.style["title_font"],
                                        bg=self.style["frame_bg"],
                                        relief="groove",
                                        borderwidth=2)
        self.frame_info.pack(pady=10, padx=10, fill="both", expand=True)

        self.frame_result = tk.LabelFrame(root,
                                          text="Результат обработки",
                                          font=self.style["title_font"],
                                          bg=self.style["frame_bg"],
                                          relief="groove",
                                          borderwidth=2)
        self.frame_result.pack(pady=10, padx=10, fill="both", expand=True)

        # Инициализация переменных
        self.matritsa = []
        self.result_matritsa = []
        self.n = 5  # Начальное нечетное значение
        self.info_text = ""
        self.gl_v_diagonal = []
        self.pob_v_diagonal = []
        self.max_element = None
        self.max_positions = []
        self.center_element = None
        self.center_position = None

    def ochistit_ramki(self):
        """Очищает все фреймы от виджетов"""
        for widget in self.frame_original.winfo_children():
            widget.destroy()
        for widget in self.frame_info.winfo_children():
            widget.destroy()
        for widget in self.frame_result.winfo_children():
            widget.destroy()

    def proverit_razmer(self):
        """Проверяет и устанавливает размер матрицы (должен быть нечетным)"""
        try:
            n = int(self.entry_n.get())
            if n <= 0:
                messagebox.showerror("Ошибка", "Размер матрицы должен быть положительным числом")
                return False
            if n % 2 == 0:
                messagebox.showerror("Ошибка", "Размер матрицы должен быть нечетным числом")
                return False
            self.n = n
            return True
        except ValueError:
            messagebox.showerror("Ошибка", "Введите целое число для размера матрицы")
            return False

    def sozdat_fiksirovannuyu_matritsu(self):
        """Создает фиксированную матрицу"""
        if not self.proverit_razmer():
            return

        self.ochistit_ramki()

        # Фиксированная матрица 5x5 с разными элементами
        self.matritsa = [[i * self.n + j + 1 for j in range(self.n)] for i in range(self.n)]

        self.otobrazit_matritsu(self.matritsa, self.frame_original, highlight_diagonals=True)

    def sozdat_sluchaynuyu_matritsu(self):
        """Создает случайную матрицу с разными элементами"""
        if not self.proverit_razmer():
            return

        self.ochistit_ramki()

        # Генерируем список уникальных чисел
        elements = random.sample(range(1, self.n * self.n * 10), self.n * self.n)
        self.matritsa = []

        for i in range(self.n):
            row = []
            for j in range(self.n):
                row.append(elements[i * self.n + j])
            self.matritsa.append(row)

        self.otobrazit_matritsu(self.matritsa, self.frame_original, highlight_diagonals=True)

    def otobrazit_matritsu(self, matritsa, frame, highlight_diagonals=False):
        """Отображает матрицу в указанном фрейме с возможностью выделения диагоналей"""
        for i in range(len(matritsa)):
            for j in range(len(matritsa[i])):
                bg_color = self.style["frame_bg"]
                fg_color = "#000000"
                relief = "ridge"

                # Выделение диагоналей
                if highlight_diagonals:
                    if i == j and i == self.n // 2:  # Центральный элемент
                        bg_color = self.style["center_color"]
                        fg_color = "white"
                    elif i == j:  # Главная диагональ
                        bg_color = self.style["main_diag_color"]
                        fg_color = "white"
                    elif i + j == self.n - 1:  # Побочная диагональ
                        bg_color = self.style["side_diag_color"]
                        fg_color = "white"

                label = tk.Label(frame,
                                 text=str(matritsa[i][j]),
                                 width=5,
                                 relief=relief,
                                 font=self.style["font"],
                                 bg=bg_color,
                                 fg=fg_color)
                label.grid(row=i, column=j, padx=2, pady=2)

    def obrabotat_matritsu(self):
        """Обрабатывает матрицу согласно условию задачи"""
        if not self.matritsa:
            messagebox.showerror("Ошибка", "Сначала создайте матрицу")
            return

        # Находим элементы на диагоналях
        self.gl_v_diagonal = []
        self.pob_v_diagonal = []

        for i in range(self.n):
            self.gl_v_diagonal.append(self.matritsa[i][i])
            self.pob_v_diagonal.append(self.matritsa[i][self.n - 1 - i])

        # Находим максимальный элемент (без использования max)
        self.max_element = self.gl_v_diagonal[0]
        self.max_positions = []

        # Проверяем главную диагональ
        for i in range(self.n):
            if self.gl_v_diagonal[i] > self.max_element:
                self.max_element = self.gl_v_diagonal[i]

        # Проверяем побочную диагональ
        for i in range(self.n):
            if self.pob_v_diagonal[i] > self.max_element:
                self.max_element = self.pob_v_diagonal[i]

        # Находим все позиции с максимальным элементом
        for i in range(self.n):
            if self.matritsa[i][i] == self.max_element:
                self.max_positions.append((i, i))
            if self.matritsa[i][self.n - 1 - i] == self.max_element:
                self.max_positions.append((i, self.n - 1 - i))

        # Выбираем первую позицию (если их несколько)
        i_max, j_max = self.max_positions[0]

        # Находим элемент на пересечении диагоналей (центр матрицы)
        center = self.n // 2
        self.center_position = (center, center)
        self.center_element = self.matritsa[center][center]

        # Меняем элементы местами
        self.result_matritsa = [row.copy() for row in self.matritsa]
        self.result_matritsa[i_max][j_max], self.result_matritsa[center][center] = \
            self.result_matritsa[center][center], self.result_matritsa[i_max][j_max]

        # Отображаем информацию
        self.ochistit_ramki()

        # Отображение исходной матрицы с выделением
        for i in range(self.n):
            for j in range(self.n):
                bg_color = self.style["frame_bg"]
                fg_color = "#000000"
                relief = "ridge"

                if (i, j) in self.max_positions:  # Максимальный элемент
                    bg_color = self.style["max_color"]
                    fg_color = "white"
                elif i == j and i == self.n // 2:  # Центральный элемент
                    bg_color = self.style["center_color"]
                    fg_color = "white"
                elif i == j:  # Главная диагональ
                    bg_color = self.style["main_diag_color"]
                    fg_color = "white"
                elif i + j == self.n - 1:  # Побочная диагональ
                    bg_color = self.style["side_diag_color"]
                    fg_color = "white"

                label = tk.Label(self.frame_original,
                                 text=str(self.matritsa[i][j]),
                                 width=5,
                                 relief=relief,
                                 font=self.style["font"],
                                 bg=bg_color,
                                 fg=fg_color)
                label.grid(row=i, column=j, padx=2, pady=2)

        # Формируем текст информации
        self.info_text = f"Главная диагональ: {self.gl_v_diagonal}\n" \
                         f"Побочная диагональ: {self.pob_v_diagonal}\n\n" \
                         f"Максимальный элемент: {self.max_element} (позиции: {self.max_positions})\n" \
                         f"Центральный элемент: {self.center_element} (позиция: {self.center_position})"

        info_label = tk.Label(self.frame_info,
                              text=self.info_text,
                              justify="left",
                              font=self.style["font"],
                              bg=self.style["frame_bg"])
        info_label.pack()

        # Отображение результата с выделением изменений
        for i in range(self.n):
            for j in range(self.n):
                bg_color = self.style["frame_bg"]
                fg_color = "#000000"
                relief = "ridge"

                if (i == i_max and j == j_max) or (i == self.center_position[0] and j == self.center_position[1]):
                    bg_color = self.style["highlight_color"]
                    fg_color = "white"
                elif i == j and i == self.n // 2:  # Центральный элемент
                    bg_color = self.style["center_color"]
                    fg_color = "white"
                elif i == j:  # Главная диагональ
                    bg_color = self.style["main_diag_color"]
                    fg_color = "white"
                elif i + j == self.n - 1:  # Побочная диагональ
                    bg_color = self.style["side_diag_color"]
                    fg_color = "white"

                label = tk.Label(self.frame_result,
                                 text=str(self.result_matritsa[i][j]),
                                 width=5,
                                 relief=relief,
                                 font=self.style["font"],
                                 bg=bg_color,
                                 fg=fg_color)
                label.grid(row=i, column=j, padx=2, pady=2)

    def export_to_file(self):
        """Экспортирует матрицы и информацию в текстовый файл"""
        if not self.matritsa or not self.result_matritsa:
            messagebox.showerror("Ошибка", "Нет данных для экспорта")
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Текстовые файлы", "*.txt"), ("Все файлы", "*.*")],
            title="Сохранить результаты"
        )

        if not file_path:
            return  # Пользователь отменил сохранение

        try:
            with open(file_path, 'w', encoding='utf-8') as file:
                file.write("Матричные операции - вариант № 7\n")
                file.write("Выполнил: Никита Ефанов, группа АА-24-08\n\n")
                file.write("Исходная матрица:\n")
                self.write_matrix_to_file(file, self.matritsa)

                file.write("\nИнформация о диагоналях:\n")
                file.write(self.info_text + "\n")

                file.write("\nРезультат обработки:\n")
                self.write_matrix_to_file(file, self.result_matritsa)

                file.write("\nОписание изменений:\n")
                file.write(f"Максимальный элемент {self.max_element} (позиции: {self.max_positions}) "
                           f"был заменен с центральным элементом {self.center_element} "
                           f"(позиция: {self.center_position})\n")

            messagebox.showinfo("Успех", f"Данные успешно экспортированы в файл:\n{file_path}")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось сохранить файл:\n{str(e)}")

    def write_matrix_to_file(self, file, matrix):
        """Записывает матрицу в файл"""
        for row in matrix:
            file.write(" ".join(f"{elem:>8}" for elem in row) + "\n")


# Запуск приложения
if __name__ == "__main__":
    root = tk.Tk()
    app = MatrixApp(root)
    root.mainloop()
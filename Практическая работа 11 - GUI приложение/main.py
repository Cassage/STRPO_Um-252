import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
import os

class GUIApplication:
    def __init__(self, root):
        self.root = root
        self.root.title("Маврин ВВ")
        self.root.geometry("600x500")
        self.root.resizable(True, True)
        
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        self.create_calculator_tab()
        self.create_checkboxes_tab()
        self.create_text_tab()
        
        self.create_menu()
    
    def create_calculator_tab(self):
        self.calc_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.calc_frame, text="Калькулятор")
        
        title_label = ttk.Label(self.calc_frame, text="Практическая работа 11: Создание GUI", 
                               font=('Arial', 14, 'bold'))
        title_label.pack(pady=10)
        
        ttk.Label(self.calc_frame, text="Первое число:").pack(pady=5)
        self.num1_entry = ttk.Entry(self.calc_frame, width=20)
        self.num1_entry.pack(pady=5)
        
        ttk.Label(self.calc_frame, text="Операция:").pack(pady=5)
        self.operation_var = tk.StringVar(value="+")
        operation_combo = ttk.Combobox(self.calc_frame, textvariable=self.operation_var,
                                      values=["+", "-", "*", "/"], state="readonly", width=17)
        operation_combo.pack(pady=5)
        
        ttk.Label(self.calc_frame, text="Второе число:").pack(pady=5)
        self.num2_entry = ttk.Entry(self.calc_frame, width=20)
        self.num2_entry.pack(pady=5)
        
        calc_button = ttk.Button(self.calc_frame, text="Вычислить", 
                                command=self.calculate)
        calc_button.pack(pady=10)
        
        ttk.Label(self.calc_frame, text="Результат:").pack(pady=5)
        self.result_label = ttk.Label(self.calc_frame, text="", 
                                     font=('Arial', 12, 'bold'), 
                                     foreground='blue')
        self.result_label.pack(pady=5)
    
    def create_checkboxes_tab(self):
        self.check_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.check_frame, text="Чекбоксы")
        
        title_label = ttk.Label(self.check_frame, text="Выбор вариантов", 
                               font=('Arial', 14, 'bold'))
        title_label.pack(pady=10)
        
        self.checkbox1_var = tk.BooleanVar()
        self.checkbox2_var = tk.BooleanVar()
        self.checkbox3_var = tk.BooleanVar()
        
        checkbox1 = ttk.Checkbutton(self.check_frame, text="Первый", 
                                   variable=self.checkbox1_var)
        checkbox1.pack(pady=5)
        
        checkbox2 = ttk.Checkbutton(self.check_frame, text="Второй", 
                                   variable=self.checkbox2_var)
        checkbox2.pack(pady=5)
        
        checkbox3 = ttk.Checkbutton(self.check_frame, text="Третий", 
                                   variable=self.checkbox3_var)
        checkbox3.pack(pady=5)
        
        show_button = ttk.Button(self.check_frame, text="Показать выбор", 
                                command=self.show_selection)
        show_button.pack(pady=20)
        
        self.selection_label = ttk.Label(self.check_frame, text="", 
                                        font=('Arial', 12), 
                                        foreground='green')
        self.selection_label.pack(pady=10)
    
    def create_text_tab(self):
        self.text_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.text_frame, text="Работа с текстом")
        
        title_label = ttk.Label(self.text_frame, text="Редактор текста", 
                               font=('Arial', 14, 'bold'))
        title_label.pack(pady=10)
        
        button_frame = ttk.Frame(self.text_frame)
        button_frame.pack(pady=10)
        
        load_button = ttk.Button(button_frame, text="Загрузить из файла", 
                                command=self.load_file)
        load_button.pack(side=tk.LEFT, padx=5)
        
        save_button = ttk.Button(button_frame, text="Сохранить в файл", 
                                command=self.save_file)
        save_button.pack(side=tk.LEFT, padx=5)
        
        clear_button = ttk.Button(button_frame, text="Очистить", 
                                 command=self.clear_text)
        clear_button.pack(side=tk.LEFT, padx=5)
        
        self.text_area = scrolledtext.ScrolledText(self.text_frame, 
                                                  width=70, height=20,
                                                  wrap=tk.WORD)
        self.text_area.pack(pady=10, padx=10, fill='both', expand=True)
        
        self.status_label = ttk.Label(self.text_frame, text="Готов к работе", 
                                     relief=tk.SUNKEN, anchor=tk.W)
        self.status_label.pack(fill=tk.X, pady=5)
    
    def create_menu(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Файл", menu=file_menu)
        file_menu.add_command(label="Новый", command=self.new_file)
        file_menu.add_command(label="Открыть", command=self.load_file)
        file_menu.add_command(label="Сохранить", command=self.save_file)
        file_menu.add_separator()
        file_menu.add_command(label="Выход", command=self.root.quit)
        
        edit_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Правка", menu=edit_menu)
        edit_menu.add_command(label="Очистить", command=self.clear_text)
        edit_menu.add_command(label="Копировать", command=self.copy_text)
        edit_menu.add_command(label="Вставить", command=self.paste_text)
        
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Справка", menu=help_menu)
        help_menu.add_command(label="О программе", command=self.show_about)
    
    def calculate(self):
        try:
            num1 = float(self.num1_entry.get())
            num2 = float(self.num2_entry.get())
            operation = self.operation_var.get()
            
            if operation == "+":
                result = num1 + num2
            elif operation == "-":
                result = num1 - num2
            elif operation == "*":
                result = num1 * num2
            elif operation == "/":
                if num2 == 0:
                    messagebox.showerror("Ошибка", "Деление на ноль!")
                    return
                result = num1 / num2
            
            self.result_label.config(text=f"Результат: {result}")
            
        except ValueError:
            messagebox.showerror("Ошибка", "Введите корректные числа!")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Произошла ошибка: {e}")
    
    def show_selection(self):
        selected = []
        
        if self.checkbox1_var.get():
            selected.append("Первый")
        if self.checkbox2_var.get():
            selected.append("Второй")
        if self.checkbox3_var.get():
            selected.append("Третий")
        
        if selected:
            message = f"Вы выбрали: {', '.join(selected)}"
            self.selection_label.config(text=message)
            messagebox.showinfo("Выбор", message)
        else:
            self.selection_label.config(text="Ничего не выбрано")
            messagebox.showwarning("Предупреждение", "Вы ничего не выбрали!")
    
    def load_file(self):
        file_path = filedialog.askopenfilename(
            title="Выберите файл для загрузки",
            filetypes=[("Текстовые файлы", "*.txt"), 
                      ("Все файлы", "*.*")]
        )
        
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as file:
                    content = file.read()
                    self.text_area.delete(1.0, tk.END)
                    self.text_area.insert(1.0, content)
                    self.status_label.config(text=f"Загружен файл: {os.path.basename(file_path)}")
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось загрузить файл: {e}")
    
    def save_file(self):
        file_path = filedialog.asksaveasfilename(
            title="Сохранить файл как",
            defaultextension=".txt",
            filetypes=[("Текстовые файлы", "*.txt"), 
                      ("Все файлы", "*.*")]
        )
        
        if file_path:
            try:
                content = self.text_area.get(1.0, tk.END)
                with open(file_path, 'w', encoding='utf-8') as file:
                    file.write(content)
                self.status_label.config(text=f"Файл сохранен: {os.path.basename(file_path)}")
                messagebox.showinfo("Успех", "Файл успешно сохранен!")
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось сохранить файл: {e}")
    
    def clear_text(self):
        self.text_area.delete(1.0, tk.END)
        self.status_label.config(text="Текст очищен")
    
    def new_file(self):
        self.clear_text()
        self.status_label.config(text="Новый файл")
    
    def copy_text(self):
        try:
            self.text_area.clipboard_clear()
            self.text_area.clipboard_append(self.text_area.selection_get())
        except tk.TclError:
            pass
    
    def paste_text(self):
        try:
            self.text_area.insert(tk.INSERT, self.text_area.clipboard_get())
        except tk.TclError:
            pass
    
    def show_about(self):
        about_text = """
GUI Приложение
Версия 1.0

Приложение с тремя вкладками:
1. Калькулятор - простые арифметические операции
2. Чекбоксы - выбор вариантов
3. Редактор текста - работа с файлами

Автор: ФИО автора
Группа: Номер группы
        """
        messagebox.showinfo("О программе", about_text)

root = tk.Tk()
app = GUIApplication(root)

root.update_idletasks()
width = root.winfo_width()
height = root.winfo_height()
x = (root.winfo_screenwidth() // 2) - (width // 2)
y = (root.winfo_screenheight() // 2) - (height // 2)
root.geometry(f"{width}x{height}+{x}+{y}")

root.mainloop()

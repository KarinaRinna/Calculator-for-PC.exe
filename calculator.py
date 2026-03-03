import tkinter as tk
from tkinter import messagebox
import math

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Калькулятор")
        self.root.geometry("300x400")
        self.root.resizable(False, False)
        
        self.expression = ""
        self.input_var = tk.StringVar()
        
        self.create_widgets()
        
    def create_widgets(self):
        # Поле ввода
        input_frame = tk.Frame(self.root, height=50)
        input_frame.pack(side=tk.TOP, fill=tk.X, padx=10, pady=10)
        
        input_entry = tk.Entry(
            input_frame, 
            textvariable=self.input_var,
            font=("Arial", 18),
            justify="right",
            state="readonly"
        )
        input_entry.pack(fill=tk.X, ipady=10)
        
        # Кнопки
        button_frame = tk.Frame(self.root)
        button_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Определение кнопок
        buttons = [
            ['C', '±', '%', '/'],
            ['7', '8', '9', '*'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['0', '.', '←', '=']
        ]
        
        for i, row in enumerate(buttons):
            for j, btn_text in enumerate(row):
                if btn_text == '0':
                    btn = tk.Button(
                        button_frame,
                        text=btn_text,
                        font=("Arial", 14),
                        command=lambda x=btn_text: self.button_click(x),
                        bg="lightgray"
                    )
                    btn.grid(row=i, column=j, columnspan=2, sticky="nsew", padx=2, pady=2)
                elif btn_text in ['/', '*', '-', '+', '=']:
                    btn = tk.Button(
                        button_frame,
                        text=btn_text,
                        font=("Arial", 14),
                        command=lambda x=btn_text: self.button_click(x),
                        bg="orange",
                        fg="white"
                    )
                    btn.grid(row=i, column=j, sticky="nsew", padx=2, pady=2)
                elif btn_text == 'C':
                    btn = tk.Button(
                        button_frame,
                        text=btn_text,
                        font=("Arial", 14),
                        command=lambda x=btn_text: self.button_click(x),
                        bg="red",
                        fg="white"
                    )
                    btn.grid(row=i, column=j, sticky="nsew", padx=2, pady=2)
                else:
                    btn = tk.Button(
                        button_frame,
                        text=btn_text,
                        font=("Arial", 14),
                        command=lambda x=btn_text: self.button_click(x),
                        bg="lightgray"
                    )
                    btn.grid(row=i, column=j, sticky="nsew", padx=2, pady=2)
        
        # Настройка весов для сетки
        for i in range(5):
            button_frame.grid_rowconfigure(i, weight=1)
        for j in range(4):
            button_frame.grid_columnconfigure(j, weight=1)
    
    def button_click(self, value):
        if value == 'C':
            self.expression = ""
            self.input_var.set("")
        
        elif value == '←':
            self.expression = self.expression[:-1]
            self.input_var.set(self.expression)
        
        elif value == '=':
            try:
                result = eval(self.expression)
                self.input_var.set(result)
                self.expression = str(result)
            except Exception:
                messagebox.showerror("Ошибка", "Неверное выражение")
                self.expression = ""
                self.input_var.set("")
        
        elif value == '±':
            if self.expression and self.expression[0] == '-':
                self.expression = self.expression[1:]
            else:
                self.expression = '-' + self.expression
            self.input_var.set(self.expression)
        
        else:
            self.expression += str(value)
            self.input_var.set(self.expression)

def main():
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()

if __name__ == "__main__":
    main()
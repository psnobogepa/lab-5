import re
import tkinter as tk
from tkinter import messagebox


class CalculatorApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Калькулятор")
        self.root.resizable(False, False)

        self.expression = tk.StringVar(value="")

        self._build_ui()

    def _build_ui(self) -> None:
        display = tk.Entry(
            self.root,
            textvariable=self.expression,
            font=("Segoe UI", 20),
            justify="right",
            bd=10,
            relief="sunken",
            state="readonly",
            readonlybackground="white",
        )
        display.grid(row=0, column=0, columnspan=4, padx=10, pady=(10, 5), sticky="nsew")

        buttons = [
            ("7", 1, 0),
            ("8", 1, 1),
            ("9", 1, 2),
            ("/", 1, 3),
            ("4", 2, 0),
            ("5", 2, 1),
            ("6", 2, 2),
            ("*", 2, 3),
            ("1", 3, 0),
            ("2", 3, 1),
            ("3", 3, 2),
            ("-", 3, 3),
            ("0", 4, 0),
            (".", 4, 1),
            ("=", 4, 2),
            ("+", 4, 3),
            ("C", 5, 0),
            ("⌫", 5, 1),
        ]

        for label, row, col in buttons:
            action = (
                self.calculate
                if label == "="
                else self.clear_expression
                if label == "C"
                else self.backspace
                if label == "⌫"
                else lambda value=label: self.add_to_expression(value)
            )
            btn = tk.Button(
                self.root,
                text=label,
                width=5,
                height=2,
                font=("Segoe UI", 16),
                command=action,
            )
            btn.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")

        for i in range(6):
            self.root.grid_rowconfigure(i, weight=1)
        for j in range(4):
            self.root.grid_columnconfigure(j, weight=1)

    def add_to_expression(self, value: str) -> None:
        self.expression.set(self.expression.get() + value)

    def clear_expression(self) -> None:
        self.expression.set("")

    def backspace(self) -> None:
        self.expression.set(self.expression.get()[:-1])

    def calculate(self) -> None:
        expr = self.expression.get()
        if not expr:
            return

        if not re.fullmatch(r"[0-9+\-*/(). ]+", expr):
            messagebox.showerror("Помилка", "Допускаються лише цифри та + - * / . ( )")
            return

        try:
            result = eval(expr, {"__builtins__": None}, {})
            self.expression.set(str(result))
        except ZeroDivisionError:
            messagebox.showerror("Помилка", "Ділення на нуль неможливе.")
        except Exception:
            messagebox.showerror("Помилка", "Невірний вираз.")


if __name__ == "__main__":
    root = tk.Tk()
    CalculatorApp(root)
    root.mainloop()


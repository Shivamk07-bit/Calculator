import tkinter as tk


class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("🧮 Calculator")
        self.root.geometry("350x450")
        self.root.config(bg="#1a1a1a")

        self.expression = ""

        self.input_text = tk.StringVar()
        entry = tk.Entry(root, textvariable=self.input_text, font=('Arial', 24), bg="#d9d9d9", bd=10, insertwidth=2,
                         width=14, borderwidth=4, relief="ridge", justify='right')
        entry.grid(row=0, column=0, columnspan=4, ipadx=8, ipady=15, pady=15)

        buttons = [
            ['7', '8', '9', '/'],
            ['4', '5', '6', '*'],
            ['1', '2', '3', '-'],
            ['0', '.', '=', '+'],
        ]
        for i, row in enumerate(buttons):
            for j, btn_text in enumerate(row):
                button = tk.Button(root, text=btn_text, padx=20, pady=20, font=('Arial', 16, 'bold'),
                                   bg="#333333", fg="white", activebackground="#00b4d8",
                                   command=lambda b=btn_text: self.on_button_click(b))
                button.grid(row=i + 1, column=j, padx=5, pady=5)
        clear_btn = tk.Button(root, text="C", padx=20, pady=20, font=('Arial', 16, 'bold'),
                              bg="#ff595e", fg="white", command=self.clear)
        clear_btn.grid(row=5, column=0, columnspan=4, sticky="we", padx=5, pady=5)

    def on_button_click(self, char):
        if char == "=":
            self.calculate()
        else:
            self.expression += str(char)
            self.input_text.set(self.expression)

    def calculate(self):
        try:
            result = str(eval(self.expression))
            self.input_text.set(result)
            self.expression = result
        except Exception:
            self.input_text.set("Error")
            self.expression = ""

    def clear(self):
        self.expression = ""
        self.input_text.set("")

if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()

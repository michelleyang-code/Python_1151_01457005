import tkinter as tk
from tkinter import messagebox##messagebox是錯誤時彈出來的視窗

def convert():
    try:
        temp = float(entry.get())#讀書入框文字
        if var.get() == 1:#按鈕是CtoF
            ans = temp * 9 / 5 + 32
            result_label.config(text=f"轉換結果：{ans:.2f} °F")
        else:
            ans = (temp - 32) * 5 / 9
            result_label.config(text=f"轉換結果：{ans:.2f} °C")
    except ValueError:
        messagebox.showerror("錯誤", "請輸入數字")

def clear():
    entry.delete(0, tk.END)
    result_label.config(text="轉換結果：")

root = tk.Tk()
root.title("溫度轉換器")
root.geometry("250x220")

tk.Label(root, text="請輸入溫度：").pack()

entry = tk.Entry(root)
entry.pack()

var = tk.IntVar(value=1)
tk.Radiobutton(root, text="攝氏 → 華氏", variable=var, value=1).pack()
tk.Radiobutton(root, text="華氏 → 攝氏", variable=var, value=2).pack()

tk.Button(root, text="轉換", command=convert).pack()
tk.Button(root, text="清除", command=clear).pack()

result_label = tk.Label(root, text="轉換結果：")
result_label.pack()

root.mainloop()
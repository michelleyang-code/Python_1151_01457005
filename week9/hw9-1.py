import tkinter as tk
from tkinter import messagebox

class TodoListApp:

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("待辦事項管理")
        self.root.geometry("360x400")
        self.root.resizable(False, False)
        self._build_ui()
        self._update_count()

    def _build_ui(self) -> None:
        main_frame = tk.Frame(self.root, padx=12, pady=12)
        main_frame.pack(fill=tk.BOTH, expand=True)
        tk.Label(main_frame, text="請輸入待辦事項：", anchor="w").pack(fill=tk.X)
        self.entry = tk.Entry(main_frame)
        self.entry.pack(fill=tk.X, pady=(4, 8))
        self.entry.bind("<Return>", lambda _event: self.add_item())
        self.entry.focus_set()

        list_frame = tk.Frame(main_frame)
        list_frame.pack(fill=tk.BOTH, expand=True)

        y_scroll = tk.Scrollbar(list_frame, orient=tk.VERTICAL)
        x_scroll = tk.Scrollbar(list_frame, orient=tk.HORIZONTAL)

        self.listbox = tk.Listbox(
            list_frame,
            selectmode=tk.SINGLE,
            yscrollcommand=y_scroll.set,
            xscrollcommand=x_scroll.set,
            activestyle="none",
        )
        y_scroll.config(command=self.listbox.yview)
        x_scroll.config(command=self.listbox.xview)

        y_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        x_scroll.pack(side=tk.BOTTOM, fill=tk.X)
        self.listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        btn_frame = tk.Frame(main_frame)
        btn_frame.pack(fill=tk.X, pady=(10, 8))

        tk.Button(btn_frame, text="新增", width=10, command=self.add_item).pack(
            side=tk.LEFT, expand=True
        )
        tk.Button(btn_frame, text="刪除選取", width=10, command=self.delete_item).pack(
            side=tk.LEFT, expand=True
        )
        tk.Button(btn_frame, text="全部清除", width=10, command=self.clear_all).pack(
            side=tk.LEFT, expand=True
        )

        self.count_label = tk.Label(main_frame, text="事項總數 : 0", anchor="w")
        self.count_label.pack(fill=tk.X)

    def _update_count(self) -> None:
        total = self.listbox.size()
        self.count_label.config(text=f"事項總數 : {total}")

    def add_item(self) -> None:
        text = self.entry.get().strip()
        if not text:
            messagebox.showwarning("輸入錯誤", "請輸入待辦事項，不得新增空白事項！")
            self.entry.focus_set()
            return

        self.listbox.insert(tk.END, text)
        self.entry.delete(0, tk.END)
        self.entry.focus_set()
        self._update_count()

    def delete_item(self) -> None:
        selected = self.listbox.curselection()
        if not selected:
            messagebox.showwarning("操作提示", "請先選取要刪除的待辦事項！")
            return

        self.listbox.delete(selected[0])
        self._update_count()

    def clear_all(self) -> None:
        if self.listbox.size() == 0:
            return
        self.listbox.delete(0, tk.END)
        self._update_count()

def main() -> None:
    root = tk.Tk()
    TodoListApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
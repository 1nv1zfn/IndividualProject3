import tkinter as tk

root = tk.Tk()
root.title("Заметки")
root.geometry("300x400")

notes = [] 

# Список для отображения
listbox = tk.Listbox(root, font=("Arial", 11))
listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

# Поле ввода
entry = tk.Entry(root, font=("Arial", 11))
entry.pack(fill=tk.X, padx=10, pady=(0,5))
entry.bind("<Return>", lambda e: add_note())  # ентер = добавить

def add_note():
    text = entry.get().strip()
    if text:
        notes.append(text)  # сохраняем
        update_list()       # обновляем экран
        entry.delete(0, tk.END)  # очищаем поле

def delete_note():
    sel = listbox.curselection()
    if sel:
        notes.pop(sel[0])  # удаляем из списка
        update_list()      # обновляем экран

def update_list():
    listbox.delete(0, tk.END)
    for i, note in enumerate(notes, 1):
        listbox.insert(tk.END, f"{i}. {note[:50]}")

# кнопки
btn_frame = tk.Frame(root)
btn_frame.pack(pady=(0,10))

tk.Button(btn_frame, text="Добавить", command=add_note, width=12).pack(side=tk.LEFT, padx=5)
tk.Button(btn_frame, text="Удалить", command=delete_note, width=12).pack(side=tk.LEFT, padx=5)

root.mainloop()  # запуск окна
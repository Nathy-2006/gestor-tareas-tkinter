"""
Nombre: Nathalia Teresa Barreiro Castro
Fecha: 5/04/2026
ING:SANCHEZ ZUÑIGA RAUL GUSTAVO
Asignatura: Programación Orientado a objetos POO "E"
Descripción:
Aplicación GUI desarrollada en Python utilizando Tkinter para la gestión de tareas.
Permite añadir, completar y eliminar tareas mediante botones y atajos de teclado.
Incluye feedback visual para diferenciar tareas completadas y pendientes.
"""
import tkinter as tk

class TaskApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestor de Tareas")

        self.tasks = []

        # Entrada
        self.entry = tk.Entry(root, width=40)
        self.entry.pack(pady=10)
        self.entry.bind("<Return>", lambda event: self.add_task())

        # Botones
        btn_frame = tk.Frame(root)
        btn_frame.pack()

        tk.Button(btn_frame, text="Añadir", command=self.add_task).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Completar", command=self.complete_task).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Eliminar", command=self.delete_task).grid(row=0, column=2, padx=5)

        # Lista
        self.listbox = tk.Listbox(root, width=50, height=10)
        self.listbox.pack(pady=10)

        # Atajos
        root.bind("<Return>", lambda event: self.add_task())
        root.bind("<c>", lambda event: self.complete_task())
        root.bind("<C>", lambda event: self.complete_task())
        root.bind("<Delete>", lambda event: self.delete_task())
        root.bind("<d>", lambda event: self.delete_task())
        root.bind("<D>", lambda event: self.delete_task())
        root.bind("<Escape>", lambda event: root.quit())

    def add_task(self):
        task_text = self.entry.get().strip()
        if task_text:
            self.tasks.append({"text": task_text, "completed": False})
            self.update_listbox()
            self.entry.delete(0, tk.END)

    def complete_task(self):
        selected = self.listbox.curselection()
        if selected:
            index = selected[0]
            self.tasks[index]["completed"] = not self.tasks[index]["completed"]
            self.update_listbox()

    def delete_task(self):
        selected = self.listbox.curselection()
        if selected:
            index = selected[0]
            del self.tasks[index]
            self.update_listbox()

    def update_listbox(self):
        self.listbox.delete(0, tk.END)
        for i, task in enumerate(self.tasks):
            text = f"✔ {task['text']}" if task["completed"] else f"☐ {task['text']}"
            self.listbox.insert(tk.END, text)

            # Solo color (esto SÍ funciona)
            if task["completed"]:
                self.listbox.itemconfig(i, fg="gray")
            else:
                self.listbox.itemconfig(i, fg="black")


if __name__ == "__main__":
    root = tk.Tk()
    app = TaskApp(root)
    root.mainloop()
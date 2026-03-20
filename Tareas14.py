import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry

# 1. FUNCIONES (Lógica del programa)
def agregar_evento():
    fecha = cal.get_date()
    hora = entry_hora.get()
    desc = entry_desc.get()

    # Verificamos que no estén vacíos
    if hora.strip() and desc.strip():
        # Insertamos en la tabla (TreeView)
        tabla.insert('', tk.END, values=(fecha, hora, desc))
        # Limpiamos los campos para el siguiente evento
        entry_hora.delete(0, tk.END)
        entry_desc.delete(0, tk.END)
    else:
        # Corregido: usamos "=" en lugar de ":"
        messagebox.showwarning(title="Atención", message="Por favor llena todos los campos")

def eliminar_evento():
    seleccion = tabla.selection()
    if seleccion:
        # Cuadro de confirmación opcional (Requisito de la tarea)
        respuesta = messagebox.askyesno("Confirmar", "¿Seguro que deseas eliminar este evento?")
        if respuesta:
            tabla.delete(seleccion)
    else:
        messagebox.showwarning(title="Error", message="Selecciona un evento de la lista para eliminar")

# 2. CONFIGURACIÓN DE LA VENTANA PRINCIPAL
root = tk.Tk()
root.title("Agenda Personal - Tarea")
root.geometry("600x500")

# 3. CONTENEDORES (Frames)
# Frame para entrada de datos (Arriba)
frame_entrada = tk.LabelFrame(root, text="Datos del Evento", padx=10, pady=10)
frame_entrada.pack(padx=20, pady=10, fill="x")

# Frame para la lista (Centro)
frame_lista = tk.Frame(root)
frame_lista.pack(padx=20, pady=10, fill="both", expand=True)

# Frame para botones (Abajo)
frame_botones = tk.Frame(root)
frame_botones.pack(pady=20)

# 4. ELEMENTOS DE ENTRADA (Labels y Entrys)
tk.Label(frame_entrada, text="Fecha:").grid(row=0, column=0, sticky="w", pady=5)
cal = DateEntry(frame_entrada, width=12, background='darkblue', foreground='white', borderwidth=2)
cal.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_entrada, text="Hora:").grid(row=1, column=0, sticky="w", pady=5)
entry_hora = tk.Entry(frame_entrada)
entry_hora.grid(row=1, column=1, padx=5, pady=5)

tk.Label(frame_entrada, text="Descripción:").grid(row=2, column=0, sticky="w", pady=5)
entry_desc = tk.Entry(frame_entrada, width=40)
entry_desc.grid(row=2, column=1, padx=5, pady=5)

# 5. CREACIÓN DE LA TABLA (TreeView)
columnas = ("Fecha", "Hora", "Descripción")
tabla = ttk.Treeview(frame_lista, columns=columnas, show="headings")

# Definir los encabezados de la tabla
for col in columnas:
    tabla.heading(col, text=col)
    tabla.column(col, minwidth=100, width=150)

# Agregar scrollbar por si hay muchos eventos
scroll = ttk.Scrollbar(frame_lista, orient="vertical", command=tabla.yview)
tabla.configure(yscroll=scroll.set)

tabla.pack(side="left", fill="both", expand=True)
scroll.pack(side="right", fill="y")

# 6. BOTONES DE ACCIÓN
btn_agregar = tk.Button(frame_botones, text="Agregar Evento", command=agregar_evento, bg="#ccffcc", width=15)
btn_agregar.pack(side="left", padx=10)

btn_eliminar = tk.Button(frame_botones, text="Eliminar Seleccionado", command=eliminar_evento, bg="#ffcccc", width=20)
btn_eliminar.pack(side="left", padx=10)

btn_salir = tk.Button(frame_botones, text="Salir", command=root.quit, width=10)
btn_salir.pack(side="left", padx=10)

# 7. INICIAR LA APLICACIÓN
root.mainloop()



"""Interfaz gráfica para el prototipo CashFlow de la sesión 2."""
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

from cashflow import Producto, Venta


class AplicacionCashFlow:
    def __init__(self, ventana):
        self.ventana = ventana
        ventana.title("CashFlow - Gestión de ventas")
        ventana.geometry("740x570")
        ventana.minsize(620, 500)

        # Catálogo de ejemplo. Los datos solo se guardan en memoria.
        self.productos = [Producto(1, "Arroz", "1.50"),
                          Producto(2, "Leche", "1.25"),
                          Producto(3, "Aceite", "3.50")]
        self.ventas = []
        self.venta = Venta(1, date.today().isoformat())
        self.cantidad = tk.StringVar(value="1")
        self.total = tk.StringVar(value="$0.00")
        self.estado = tk.StringVar(value="Venta 1 | En curso")
        self.crear_vistas()

    def crear_vistas(self):
        ttk.Label(self.ventana, text="CashFlow", font=("TkDefaultFont", 21, "bold")).pack(pady=(16, 2))
        ttk.Label(self.ventana, text="Sistema de ventas | EsmeTech").pack(pady=(0, 10))
        self.pestanas = ttk.Notebook(self.ventana)
        self.pestanas.pack(fill="both", expand=True, padx=16, pady=(0, 16))
        nueva = ttk.Frame(self.pestanas, padding=12)
        historial = ttk.Frame(self.pestanas, padding=12)
        self.pestanas.add(nueva, text="Nueva venta")
        self.pestanas.add(historial, text="Ventas registradas")

        ttk.Label(nueva, textvariable=self.estado).pack(anchor="w", pady=(0, 8))
        controles = ttk.Frame(nueva)
        controles.pack(fill="x", pady=(0, 10))
        ttk.Label(controles, text="Producto").grid(row=0, column=0, sticky="w")
        ttk.Label(controles, text="Cantidad").grid(row=0, column=1, sticky="w", padx=8)
        self.selector = ttk.Combobox(controles, state="readonly", width=28,
            values=[f"{p.nombre} - ${p.precio:.2f}" for p in self.productos])
        self.selector.grid(row=1, column=0, sticky="ew")
        self.selector.current(0)
        ttk.Entry(controles, textvariable=self.cantidad, width=8).grid(row=1, column=1, padx=8)
        ttk.Button(controles, text="Agregar", command=self.agregar).grid(row=1, column=2)
        controles.columnconfigure(0, weight=1)

        self.tabla = ttk.Treeview(nueva, columns=("producto", "cantidad", "precio", "subtotal"),
                                  show="headings", height=7)
        for col, titulo, ancho in [("producto", "Producto", 160), ("cantidad", "Cantidad", 80),
                                   ("precio", "Precio unitario", 115), ("subtotal", "Subtotal", 115)]:
            self.tabla.heading(col, text=titulo)
            self.tabla.column(col, width=ancho, anchor="w" if col == "producto" else "center")
        self.tabla.pack(fill="both", expand=True)
        ttk.Button(nueva, text="Quitar seleccionado", command=self.quitar).pack(anchor="w", pady=6)
        pie = ttk.Frame(nueva)
        pie.pack(fill="x", pady=6)
        ttk.Label(pie, text="Total:", font=("TkDefaultFont", 13)).pack(side="left")
        ttk.Label(pie, textvariable=self.total, font=("TkDefaultFont", 16, "bold")).pack(side="left", padx=8)
        ttk.Button(pie, text="Finalizar venta", command=self.finalizar).pack(side="right")

        self.lista = ttk.Treeview(historial, columns=("venta", "fecha", "total"), show="headings", height=6)
        for col, titulo in [("venta", "Venta"), ("fecha", "Fecha"), ("total", "Total")]:
            self.lista.heading(col, text=titulo)
            self.lista.column(col, width=120, anchor="center")
        self.lista.pack(fill="x")
        self.lista.bind("<<TreeviewSelect>>", self.mostrar_seleccion)
        ttk.Label(historial, text="Comprobante").pack(anchor="w", pady=(10, 3))
        self.comprobante = tk.Text(historial, height=9, wrap="word", state="disabled")
        self.comprobante.pack(fill="both", expand=True)
        ttk.Label(historial, text="Historial disponible durante esta ejecución.").pack(anchor="w", pady=5)

    def agregar(self):
        try:
            cantidad = int(self.cantidad.get())
            indice = self.selector.current()
            if indice < 0:
                raise ValueError("Selecciona un producto")
            self.venta.agregar_producto(self.productos[indice], cantidad)
        except ValueError:
            messagebox.showwarning("Dato no válido", "Selecciona un producto e ingresa una cantidad entera positiva.")
            return
        self.actualizar_tabla()
        self.cantidad.set("1")

    def actualizar_tabla(self):
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)
        for i, detalle in enumerate(self.venta.detalles):
            self.tabla.insert("", "end", iid=str(i), values=(detalle.producto.nombre,
                detalle.cantidad, f"${detalle.precio_unitario:.2f}", f"${detalle.calcular_subtotal():.2f}"))
        self.total.set(f"${self.venta.calcular_total():.2f}")

    def quitar(self):
        seleccion = self.tabla.selection()
        for indice in sorted(map(int, seleccion), reverse=True):
            del self.venta.detalles[indice]
        self.actualizar_tabla()

    def finalizar(self):
        if not self.venta.detalles:
            messagebox.showwarning("Venta vacía", "Agrega al menos un producto.")
            return
        venta = self.venta
        self.ventas.append(venta)
        self.lista.insert("", "end", iid=str(venta.id_venta), values=(venta.id_venta,
                          venta.fecha, f"${venta.calcular_total():.2f}"))
        self.venta = Venta(venta.id_venta + 1, date.today().isoformat())
        self.estado.set(f"Venta {self.venta.id_venta} | En curso")
        self.actualizar_tabla()
        self.pestanas.select(1)
        self.lista.selection_set(str(venta.id_venta))
        self.mostrar_seleccion()

    def mostrar_seleccion(self, evento=None):
        seleccion = self.lista.selection()
        if seleccion:
            venta = next(v for v in self.ventas if v.id_venta == int(seleccion[0]))
            self.comprobante.config(state="normal")
            self.comprobante.delete("1.0", "end")
            self.comprobante.insert("1.0", venta.generar_comprobante())
            self.comprobante.config(state="disabled")


if __name__ == "__main__":
    ventana = tk.Tk()
    app = AplicacionCashFlow(ventana)
    ventana.mainloop()

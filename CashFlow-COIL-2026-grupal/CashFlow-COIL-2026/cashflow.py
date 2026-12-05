"""CashFlow: prototipo de ventas con POO (COIL, sesión 2)."""
from decimal import Decimal


class Producto:
    def __init__(self, id_producto: int, nombre: str, precio: str):
        self.id_producto = id_producto
        self.nombre = nombre
        self.cambiar_precio(precio)

    def cambiar_precio(self, precio: str) -> None:
        valor = Decimal(precio)
        if not valor.is_finite() or valor < 0:
            raise ValueError("Precio no válido")
        self.precio = valor.quantize(Decimal("0.01"))


class DetalleVenta:
    def __init__(self, producto: Producto, cantidad: int):
        if not isinstance(cantidad, int) or cantidad <= 0:
            raise ValueError("La cantidad debe ser un entero positivo")
        self.producto = producto
        self.cantidad = cantidad
        self.precio_unitario = producto.precio

    def calcular_subtotal(self) -> Decimal:
        return self.precio_unitario * self.cantidad


class Venta:
    def __init__(self, id_venta: int, fecha: str):
        self.id_venta = id_venta
        self.fecha = fecha
        self.detalles: list[DetalleVenta] = []

    def agregar_producto(self, producto: Producto, cantidad: int) -> None:
        self.detalles.append(DetalleVenta(producto, cantidad))

    def calcular_total(self) -> Decimal:
        return sum((d.calcular_subtotal() for d in self.detalles),
                   Decimal("0.00"))

    def generar_comprobante(self) -> str:
        lineas = [f"Venta {self.id_venta} | {self.fecha}"]
        for d in self.detalles:
            lineas.append(f"{d.producto.nombre} x{d.cantidad}: "
                          f"${d.calcular_subtotal():.2f}")
        lineas.append(f"Total: ${self.calcular_total():.2f}")
        return "\n".join(lineas)


# Objetos y pruebas de funcionamiento.
if __name__ == "__main__":
    arroz = Producto(1, "Arroz", "1.50")
    leche = Producto(2, "Leche", "1.25")
    venta1 = Venta(1, "2026-12-02")
    venta1.agregar_producto(arroz, 2)
    venta1.agregar_producto(leche, 3)
    assert venta1.calcular_total() == Decimal("6.75")

    arroz.cambiar_precio("1.75")
    venta2 = Venta(2, "2026-12-02")
    venta2.agregar_producto(arroz, 1)
    assert venta2.calcular_total() == Decimal("1.75")
    assert venta1.calcular_total() == Decimal("6.75")

    print(venta1.generar_comprobante())
    print()
    print(venta2.generar_comprobante())
    print("Pruebas superadas.")

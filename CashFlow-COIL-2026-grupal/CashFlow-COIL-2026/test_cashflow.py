import unittest
from decimal import Decimal
from cashflow import Producto, Venta


class PruebasCashFlow(unittest.TestCase):
    def setUp(self):
        self.arroz = Producto(1, "Arroz", "1.50")
        self.leche = Producto(2, "Leche", "1.25")
        self.venta = Venta(1, "2026-12-02")

    def test_total(self):
        self.venta.agregar_producto(self.arroz, 2)
        self.venta.agregar_producto(self.leche, 3)
        self.assertEqual(self.venta.calcular_total(), Decimal("6.75"))

    def test_cantidad_invalida(self):
        for cantidad in (0, -1, 1.5):
            with self.subTest(cantidad=cantidad):
                with self.assertRaises(ValueError):
                    self.venta.agregar_producto(self.arroz, cantidad)
        self.assertEqual(self.venta.detalles, [])

    def test_precio_negativo(self):
        with self.assertRaises(ValueError):
            self.arroz.cambiar_precio("-1")
        self.assertEqual(self.arroz.precio, Decimal("1.50"))

    def test_precio_historico(self):
        self.venta.agregar_producto(self.arroz, 2)
        self.arroz.cambiar_precio("1.75")
        self.assertEqual(self.venta.calcular_total(), Decimal("3.00"))

    def test_comprobante(self):
        self.venta.agregar_producto(self.leche, 3)
        self.assertIn("Leche x3: $3.75", self.venta.generar_comprobante())
        self.assertIn("Total: $3.75", self.venta.generar_comprobante())

    def test_venta_vacia(self):
        self.assertEqual(self.venta.calcular_total(), Decimal("0.00"))


if __name__ == "__main__":
    unittest.main()

import unittest


class Episodio(unittest.TestCase):
    def test_episodio_2(self):
        import sqlite3
        from agente import ciclo
        with self.assertRaisesRegex(ValueError, "motivo"):
            ciclo(sqlite3.connect(":memory:"), 2, lambda *_: {"accion":"investigar_ip"})

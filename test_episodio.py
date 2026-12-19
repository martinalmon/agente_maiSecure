import unittest


class Episodio(unittest.TestCase):
    def test_episodio_1(self):
        from agente import regla
        for tipo, n in [("CSS",40), ("imagenes",55)]:
            with self.subTest(tipo=tipo):
                self.assertEqual(regla(tipo,n,200), "permitir")

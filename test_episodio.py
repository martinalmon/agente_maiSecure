import unittest


class Episodio(unittest.TestCase):
    def test_episodio_5(self):
        from contextlib import redirect_stdout
        from io import StringIO
        from agente import evaluar
        salida = StringIO()
        with redirect_stdout(salida):
            evaluar(None)
        self.assertEqual(salida.getvalue().count("vueltas=2"), 10)

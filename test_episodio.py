import unittest


class Episodio(unittest.TestCase):
    def test_episodio_3(self):
        from rag import buscar
        self.assertIn("recursos.txt#1", [f for _, f, _ in buscar("CSS")])

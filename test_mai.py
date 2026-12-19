import sqlite3
import unittest
from unittest.mock import patch
from agente import ciclo, regla
from rag import buscar, responder
from chat import chat


class Pruebas(unittest.TestCase):
    def test_limite(self):
        self.assertEqual(regla("publica", 30, 200), "permitir")
        self.assertEqual(regla("publica", 31, 200), "bloquear")

    def test_sensibles(self):
        self.assertEqual(regla("sensible", 4, 404), "permitir")
        self.assertEqual(regla("sensible", 5, 404), "bloquear")

    def test_fuente(self):
        self.assertEqual(buscar("recursos CSS")[0][1], "recursos.txt#1")

    def test_sin_fuentes(self):
        self.assertIn("Sin evidencia", responder("astronomía"))

    def test_memoria(self):
        with patch("builtins.input", side_effect=["uno", "dos", "/limpiar", "tres", "/salir"]), patch("chat.consultar", return_value="ok") as modelo, patch("builtins.print"):
            chat()
            self.assertEqual([len(c.args[0]) for c in modelo.call_args_list], [2, 4, 2])

    def test_registro(self):
        db = sqlite3.connect(":memory:")
        self.assertTrue(ciclo(db, 2, None)["bloqueo_activo"])
        self.assertFalse(ciclo(db, 1, None)["bloqueo_activo"])
        self.assertEqual(db.execute("SELECT count(*) FROM bitacora").fetchone()[0], 2)

    def test_sin_evidencia(self):
        with self.assertRaises(ValueError):
            ciclo(sqlite3.connect(":memory:"), 1, lambda *_: {"accion": "bloquear"})

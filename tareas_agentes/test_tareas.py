import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch, Mock
import t3_asistente as a
from t2_03_similitud import coseno


class Pruebas(unittest.TestCase):
    def test_coseno(self):
        self.assertEqual(coseno([1,0], [0,1]), 0)
        self.assertEqual(coseno([2,0], [1,0]), 1)

    def test_lectura(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(a, "NOTAS", Path(tmp)/"notas"):
            (Path(tmp)/"externa.txt").write_text("externa")
            with self.assertRaises(FileNotFoundError):
                a.leer_nota("../externa.txt")
            a.guardar_nota("local.txt", "prueba")
            self.assertEqual(a.leer_nota("local.txt"), "prueba")
            with self.assertRaises(FileExistsError):
                a.guardar_nota("local.txt", "otro")

    def test_denegado(self):
        llamada = Mock()
        llamada.function.name = "recordar"
        llamada.function.arguments = {"dato":"prueba"}
        r = Mock(prompt_eval_count=10, eval_count=5)
        r.message.tool_calls = [llamada]
        r.message.content = ""
        with tempfile.TemporaryDirectory() as tmp, patch.object(a, "BITACORA", Path(tmp)/"log"), patch.object(a, "MEMORIA", Path(tmp)/"mem"), patch.object(a, "MAX_VUELTAS", 1), patch.object(a.ollama, "chat", return_value=r), patch("builtins.input", return_value="n"):
            h = []
            a.ciclo("recuerda", h)
            self.assertFalse(a.MEMORIA.exists())
            self.assertEqual(h[-1]["content"], "Permiso denegado")

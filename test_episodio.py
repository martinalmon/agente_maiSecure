import unittest


class Episodio(unittest.TestCase):
    def test_episodio_4(self):
        from unittest.mock import patch
        from io import BytesIO
        from chat import consultar
        datos = BytesIO(b'{"done_reason":"length","message":{"content":"incompleto"}}')
        with patch("chat.urllib.request.urlopen", return_value=datos):
            with self.assertRaisesRegex(RuntimeError, "truncada"):
                consultar([{"role":"user","content":"Explica HTTP"}])

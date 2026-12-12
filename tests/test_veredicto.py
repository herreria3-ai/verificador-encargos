import unittest

from verificador.veredicto import Comprobacion, juzgar


class TestVeredicto(unittest.TestCase):
    def test_todo_en_verde(self):
        v = juzgar([Comprobacion("tests", True, "542 OK"),
                    Comprobacion("presupuesto", True, "271/300")])
        self.assertTrue(v.ok)
        self.assertEqual(v.motivos, [])
        self.assertEqual(len(v.comprobaciones), 2)

    def test_una_roja_tumba_el_veredicto(self):
        v = juzgar([Comprobacion("tests", True, "542 OK"),
                    Comprobacion("contraste", False, "NO CUADRA en 7 de 9 pasadas")])
        self.assertFalse(v.ok)
        self.assertEqual(v.motivos, ["NO CUADRA en 7 de 9 pasadas"])

    def test_sin_comprobaciones_no_es_verde(self):
        v = juzgar([])
        self.assertFalse(v.ok)
        self.assertEqual(len(v.motivos), 1)


if __name__ == "__main__":
    unittest.main()

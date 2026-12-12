import unittest

from verificador.informe import markdown
from verificador.veredicto import Comprobacion, Veredicto


class TestInforme(unittest.TestCase):
    def test_informe_rojo_lleva_cifras_y_enlace(self):
        v = Veredicto(ok=False,
                      motivos=["NO CUADRA en 7 de 9 pasadas"],
                      comprobaciones=[Comprobacion("tests", True, "542 OK"),
                                      Comprobacion("contraste", False, "NO CUADRA en 7 de 9 pasadas")])
        texto = markdown(v, "PR #51", "https://github.com/o/r/pull/51")
        self.assertIn("PR #51", texto)
        self.assertIn("542 OK", texto)
        self.assertIn("NO CUADRA en 7 de 9 pasadas", texto)
        self.assertIn("https://github.com/o/r/pull/51", texto)
        self.assertNotIn("|", texto)
        self.assertNotIn("#", texto)

    def test_informe_verde_no_inventa_motivos(self):
        v = Veredicto(ok=True, motivos=[], comprobaciones=[Comprobacion("tests", True, "542 OK")])
        texto = markdown(v, "PR #51")
        self.assertIn("542 OK", texto)
        self.assertNotIn("Motivos", texto)


if __name__ == "__main__":
    unittest.main()

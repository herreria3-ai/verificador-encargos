import sys
import tempfile
import unittest
from pathlib import Path

from verificador.ejecutar import ejecutar


class TestEjecutar(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def test_comando_que_termina_bien(self):
        r = ejecutar([sys.executable, "-c", "print('hola')"], cwd=self.tmp)
        self.assertEqual(r.rc, 0)
        self.assertIn("hola", r.salida)
        self.assertGreaterEqual(r.segundos, 0)

    def test_un_fallo_no_es_excepcion(self):
        r = ejecutar([sys.executable, "-c", "import sys; sys.exit(3)"], cwd=self.tmp)
        self.assertEqual(r.rc, 3)

    def test_captura_stderr(self):
        r = ejecutar([sys.executable, "-c", "import sys; print('ojo', file=sys.stderr)"],
                     cwd=self.tmp)
        self.assertIn("ojo", r.salida)

    def test_timeout_devuelve_124(self):
        r = ejecutar([sys.executable, "-c", "import time; time.sleep(30)"],
                     cwd=self.tmp, timeout=1)
        self.assertEqual(r.rc, 124)
        self.assertLess(r.segundos, 10)

    def test_orden_inexistente_devuelve_127(self):
        r = ejecutar(["no-existe-esta-orden-jamas"], cwd=self.tmp)
        self.assertEqual(r.rc, 127)
        self.assertTrue(r.salida)


if __name__ == "__main__":
    unittest.main()

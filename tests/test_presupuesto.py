import tempfile
import unittest
from pathlib import Path

from verificador.presupuesto import medir


class TestPresupuesto(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.a = self.tmp / "a.py"
        self.b = self.tmp / "b.py"
        self.a.write_text("\n".join(f"x{i} = {i}" for i in range(10)) + "\n", encoding="utf-8")
        self.b.write_text("\n".join(f"y{i} = {i}" for i in range(20)) + "\n", encoding="utf-8")

    def test_cuenta_y_marca_exceso(self):
        r = medir([self.a, self.b], maximo=15)
        self.assertEqual(r["total"], 30)
        self.assertEqual(r["por_fichero"]["a.py"], 10)
        self.assertEqual(r["por_fichero"]["b.py"], 20)
        self.assertEqual(r["exceso"], ["b.py"])
        self.assertFalse(r["ok"])

    def test_ignora_vacias_y_comentarios(self):
        self.a.write_text("# cabecera\n\n\nx = 1\n\n# nota\ny = 2\n", encoding="utf-8")
        r = medir([self.a], maximo=10)
        self.assertEqual(r["por_fichero"]["a.py"], 2)
        self.assertTrue(r["ok"])

    def test_fichero_que_no_existe(self):
        falta = self.tmp / "no_esta.py"
        r = medir([self.a, falta], maximo=50)
        self.assertEqual(r["faltan"], ["no_esta.py"])
        self.assertFalse(r["ok"])

    def test_justo_en_el_limite_pasa(self):
        self.a.write_text("\n".join(f"z{i} = {i}" for i in range(15)) + "\n", encoding="utf-8")
        r = medir([self.a], maximo=15)
        self.assertTrue(r["ok"])


if __name__ == "__main__":
    unittest.main()

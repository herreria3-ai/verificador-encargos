import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from verificador.clonar import ErrorClonado, clonar


def git(*args, cwd):
    subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True)


class TestClonar(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.origen = self.tmp / "origen"
        self.origen.mkdir()
        git("init", "-q", cwd=self.origen)
        git("config", "user.email", "t@t", cwd=self.origen)
        git("config", "user.name", "t", cwd=self.origen)
        (self.origen / "README.md").write_text("hola\n", encoding="utf-8")
        git("add", "-A", cwd=self.origen)
        git("commit", "-qm", "primero", cwd=self.origen)

    def test_trae_la_rama_al_destino(self):
        destino = clonar(f"file://{self.origen.as_posix()}", "HEAD", self.tmp / "copia")
        self.assertTrue((Path(destino) / "README.md").exists())
        self.assertEqual((Path(destino) / "README.md").read_text(encoding="utf-8"), "hola\n")

    def test_ref_inexistente_lanza_con_el_error_dentro(self):
        with self.assertRaises(ErrorClonado) as ctx:
            clonar(f"file://{self.origen.as_posix()}", "no-existe", self.tmp / "copia2")
        self.assertTrue(str(ctx.exception))

    def test_destino_con_contenido_no_se_reclona(self):
        d = self.tmp / "copia3"
        d.mkdir()
        (d / "marca.txt").write_text("mio\n", encoding="utf-8")
        out = clonar(f"file://{self.origen.as_posix()}", "HEAD", d)
        self.assertTrue((Path(out) / "marca.txt").exists())


if __name__ == "__main__":
    unittest.main()

"""Testes das fórmulas. Para rodar: python testes.py

Os valores de referência vêm de uma simulação numérica independente (método dos
momentos, solo uniforme), exceto o da malha, calculado à mão pela fórmula de Sverak.
"""
import subprocess
import sys
import unittest
from pathlib import Path

import formulas

PASTA = Path(__file__).resolve().parent


class TestFormulas(unittest.TestCase):
    def perto(self, calculado, referencia, tolerancia=0.03):
        self.assertLessEqual(abs(calculado - referencia) / referencia, tolerancia,
                             f"{calculado:.2f} longe de {referencia:.2f}")

    def test_haste_unica(self):
        self.perto(formulas.haste_unica(100, 3, 0.016), 33.25)

    def test_hastes_em_linha(self):
        self.perto(formulas.hastes_em_linha(100, 3, 2.4, 0.016, 2.4), 16.43)
        self.perto(formulas.hastes_em_linha(100, 3, 2.4, 0.016, 4.8), 15.08)
        self.perto(formulas.hastes_em_linha(100, 10, 2.4, 0.016, 4.8), 5.23)

    def test_condutor_horizontal(self):
        self.perto(formulas.condutor_horizontal(100, 15, 0.010, 0.6), 10.54)

    def test_malha(self):
        # 1/24 + 0,037268 x (1 + 1/1,372678) = 0,106084
        self.assertAlmostEqual(formulas.malha(100, 36, 24, 0.5), 10.6084, places=3)

    def test_uma_haste_em_linha_igual_a_haste_unica(self):
        self.assertEqual(formulas.hastes_em_linha(100, 1, 3, 0.016, 3),
                         formulas.haste_unica(100, 3, 0.016))

    def test_mais_espacamento_reduz_resistencia(self):
        self.assertLess(formulas.hastes_em_linha(100, 3, 2.4, 0.016, 4.8),
                        formulas.hastes_em_linha(100, 3, 2.4, 0.016, 2.4))

    def test_resistencia_proporcional_ao_solo(self):
        self.assertAlmostEqual(formulas.malha(200, 36, 24, 0.5),
                               2 * formulas.malha(100, 36, 24, 0.5))


class TestTerminal(unittest.TestCase):
    def test_resultados_do_programa(self):
        casos = {
            "1 100 3 0.016": "33.49",
            "2 100 3 2.4 0.016 2.4": "16.32",
            "3 100 15 0.010 0.6": "10.61",
            "4 100 36 24 0.5": "10.61",
        }
        for entrada, esperado in casos.items():
            with self.subTest(entrada=entrada):
                saida = subprocess.run(
                    [sys.executable, "-X", "utf8", str(PASTA / "Calculo_Simples.py")],
                    input=entrada.replace(" ", "\n") + "\n",
                    capture_output=True, encoding="utf-8", timeout=30).stdout
                self.assertIn(f"calculada: {esperado} Ω", saida)
                self.assertNotIn("Erro", saida)


if __name__ == "__main__":
    unittest.main()

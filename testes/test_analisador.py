import unittest
from datetime import datetime, timedelta

from ferramentas.src.regras import (
    detectar_forca_bruta,
    detectar_password_spraying,
    classificar_falhas_usuario
)


class TesteForcaBruta(unittest.TestCase):

    def test_detecta_dez_tentativas_em_cinco_minutos(self):
        horario_base = datetime(2026, 11, 25, 10, 0, 0)
        horarios = [
            horario_base + timedelta(seconds=i * 30)
            for i in range(10)
        ]

        resultado = detectar_forca_bruta(horarios)
        self.assertTrue(resultado)

    def test_nao_detecta_menos_de_dez_tentativas(self):
        horario_base = datetime(2026, 11, 25, 10, 0, 0)
        horarios = [
            horario_base + timedelta(seconds=i * 30)
            for i in range(9)
        ]

        resultado = detectar_forca_bruta(horarios)
        self.assertFalse(resultado)

    def test_nao_detecta_dez_tentativas_fora_de_cinco_minutos(self):
        horario_base = datetime(2026, 11, 25, 10, 0, 0)
        horarios = [
            horario_base + timedelta(minutes=i)
            for i in range(10)
        ]

        resultado = detectar_forca_bruta(horarios)
        self.assertFalse(resultado)

    def test_detecta_password_spraying_com_tres_contas(self):
        horario_base = datetime(2026, 11, 25, 10, 0, 0)

        tentativas = [
            ("usuario1", horario_base),
            ("usuario2", horario_base + timedelta(seconds=30)),
            ("usuario3", horario_base + timedelta(seconds=60))
        ]

        resultado = detectar_password_spraying(tentativas)
        self.assertTrue(resultado)

    def test_nao_detecta_password_spraying_com_duas_contas(self):
        horario_base = datetime(2026, 11, 25, 10, 0, 0)

        tentativas = [
            ("usuario1", horario_base),
            ("usuario2", horario_base + timedelta(seconds=30))
        ]

        resultado = detectar_password_spraying(tentativas)
        self.assertFalse(resultado)

    def test_nao_detecta_password_spraying_fora_de_cinco_minutos(self):
        horario_base = datetime(2026, 11, 25, 10, 0, 0)

        tentativas = [
            ("usuario1", horario_base),
            ("usuario2", horario_base + timedelta(minutes=6)),
            ("usuario3", horario_base + timedelta(minutes=12))
        ]

        resultado = detectar_password_spraying(tentativas)
        self.assertFalse(resultado)

    def test_nao_detecta_password_spraying_na_mesma_conta(self):
        horario_base = datetime(2026, 11, 25, 10, 0, 0)

        tentativas = [
            ("usuario1", horario_base),
            ("usuario1", horario_base + timedelta(seconds=30)),
            ("usuario1", horario_base + timedelta(seconds=60)),
            ("usuario1", horario_base + timedelta(seconds=90)),
            ("usuario1", horario_base + timedelta(seconds=120))
        ]

        resultado = detectar_password_spraying(tentativas)
        self.assertFalse(resultado)


    def test_classifica_cinco_falhas_como_medio(self):
        horario_base = datetime(2026, 11, 25, 10, 0, 0)

        horarios = [
            horario_base + timedelta(seconds=i * 30)
            for i in range(5)
        ]

        resultado = classificar_falhas_usuario(horarios)
        self.assertEqual(resultado, "MEDIO")

    def test_classifica_quatro_falhas_como_baixo(self):
        horario_base = datetime(2026, 11, 25, 10, 0, 0)

        horarios = [
            horario_base + timedelta(seconds=i * 30)
            for i in range(4)
        ]

        resultado = classificar_falhas_usuario(horarios)
        self.assertEqual(resultado, "BAIXO")
if __name__ == "__main__":
    unittest.main()
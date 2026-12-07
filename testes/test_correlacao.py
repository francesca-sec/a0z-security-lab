import unittest
from datetime import datetime, timedelta

from ferramentas.src.regras import detectar_incidente_correlacionado


def criar_registros(horario_base, quantidade=10, usuarios=("operador", "administrador", "teste"), intervalo_segundos=20):
    return [
        (usuarios[i % len(usuarios)], horario_base + timedelta(seconds=i * intervalo_segundos))
        for i in range(quantidade)
    ]


class TesteIncidenteCorrelacionado(unittest.TestCase):

    def test_detecta_incidente_com_tres_condicoes(self):
        horario_base = datetime(2026, 11, 25, 2, 0, 0)
        registros = criar_registros(horario_base)

        self.assertTrue(detectar_incidente_correlacionado(registros))

    def test_nao_detecta_menos_de_dez_tentativas(self):
        horario_base = datetime(2026, 11, 25, 2, 0, 0)
        registros = criar_registros(horario_base, quantidade=9)

        self.assertFalse(detectar_incidente_correlacionado(registros))

    def test_nao_detecta_menos_de_tres_contas(self):
        horario_base = datetime(2026, 11, 25, 2, 0, 0)
        registros = criar_registros(
            horario_base,
            usuarios=("operador", "administrador")
        )

        self.assertFalse(detectar_incidente_correlacionado(registros))

    def test_nao_detecta_em_horario_normal(self):
        horario_base = datetime(2026, 11, 25, 10, 0, 0)
        registros = criar_registros(horario_base)

        self.assertFalse(detectar_incidente_correlacionado(registros))

    def test_nao_detecta_tentativas_fora_da_janela_de_cinco_minutos(self):
        horario_base = datetime(2026, 11, 25, 2, 0, 0)
        registros = criar_registros(
            horario_base,
            intervalo_segundos=40
        )

        self.assertFalse(detectar_incidente_correlacionado(registros))


if __name__ == "__main__":
    unittest.main()

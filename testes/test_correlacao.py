import unittest
from datetime import datetime, timedelta


def detectar_incidente_correlacionado(registros):
    """
    Detecta 10 ou mais tentativas,
    envolvendo pelo menos 3 contas diferentes,
    com tentativa em horario incomum,
    dentro de uma janela de 5 minutos.
    """

    for usuario, horario in registros:
        inicio = horario - timedelta(minutes=5)

        eventos_intervalo = [
            (nome, data_hora)
            for nome, data_hora in registros
            if inicio <= data_hora <= horario
        ]

        contas_intervalo = {
            nome for nome, data_hora in eventos_intervalo
        }

        horario_incomum = any(
            data_hora.hour >= 22 or data_hora.hour < 6
            for nome, data_hora in eventos_intervalo
        )

        if (
            len(eventos_intervalo) >= 10
            and len(contas_intervalo) >= 3
            and horario_incomum
        ):
            return True

    return False


class TesteIncidenteCorrelacionado(unittest.TestCase):

    def test_detecta_incidente_com_tres_condicoes(self):
        horario_base = datetime(2026, 11, 25, 2, 0, 0)

        registros = [
            ("operador", horario_base + timedelta(seconds=i * 20))
            for i in range(4)
        ]

        registros += [
            ("administrador", horario_base + timedelta(seconds=80)),
            ("teste", horario_base + timedelta(seconds=100)),
            ("operador", horario_base + timedelta(seconds=120)),
            ("administrador", horario_base + timedelta(seconds=140)),
            ("teste", horario_base + timedelta(seconds=160)),
            ("operador", horario_base + timedelta(seconds=180)),
        ]

        resultado = detectar_incidente_correlacionado(registros)

        self.assertTrue(resultado)


if __name__ == "__main__":
    unittest.main()
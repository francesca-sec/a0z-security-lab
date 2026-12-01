from datetime import timedelta


def classificar_falhas_usuario(horarios, limite=5, janela_minutos=5):
    """
    Classifica as falhas de login de um usuário.
    """
    for horario in horarios:
        inicio = horario - timedelta(minutes=janela_minutos)

        falhas = [
            h for h in horarios
            if inicio <= h <= horario
        ]

        if len(falhas) >= limite:
            return "MEDIO"

    return "BAIXO"


def detectar_forca_bruta(horarios, limite=10, janela_minutos=5):
    """
    Detecta várias tentativas de login dentro de uma janela de tempo.
    """
    for horario in horarios:
        inicio = horario - timedelta(minutes=janela_minutos)

        tentativas = [
            h for h in horarios
            if inicio <= h <= horario
        ]

        if len(tentativas) >= limite:
            return True

    return False


def detectar_password_spraying(
    tentativas,
    limite_contas=3,
    janela_minutos=5
):
    """
    Detecta tentativas contra três ou mais contas
    diferentes dentro de uma janela de cinco minutos.
    """
    for usuario, horario in tentativas:
        inicio = horario - timedelta(minutes=janela_minutos)

        contas = {
            nome_usuario
            for nome_usuario, data_hora in tentativas
            if inicio <= data_hora <= horario
        }

        if len(contas) >= limite_contas:
            return True

    return False


def detectar_incidente_correlacionado(registros):
    """
    Detecta incidente com 10 tentativas,
    3 contas diferentes e horario incomum,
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
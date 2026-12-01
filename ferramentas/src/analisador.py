from pathlib import Path
from datetime import datetime, timedelta
from regras import (
    detectar_forca_bruta,
    detectar_password_spraying,
    classificar_falhas_usuario,
    detectar_incidente_correlacionado
)

# REFERENCIAS MITRE ATT&CK
MITRE_BRUTE_FORCE = "T1110"
MITRE_PASSWORD_SPRAYING = "T1110.003"

CAMINHO_LOG = Path(__file__).parent.parent.parent / "logs" / "eventos.log"


def ler_eventos():
    with open(CAMINHO_LOG, "r", encoding="utf-8") as arquivo:
        eventos = arquivo.readlines()

    return eventos


eventos = ler_eventos()
falhas_por_usuario = {}
falhas_com_horario = []
usuarios_por_ip = {}
falhas_por_ip = {}
eventos_por_ip = {}
tentativas_password_spraying = {}

ips_forca_bruta = set()
ips_multiplas_contas = set()
ips_horario_incomum = set()
for evento in eventos:
    if "LOGIN_FAILED" in evento:
        partes = evento.strip().split("|")

        if len(partes) < 4:
            continue

        usuario = partes[2].split("=")[1].strip()
        ip = partes[3].split("=")[1].strip()

        data_hora = datetime.strptime(
            partes[0].strip(), "%Y-%m-%d %H:%M:%S"
        )

        if ip not in eventos_por_ip:
            eventos_por_ip[ip] = []

        eventos_por_ip[ip].append((usuario, data_hora))

        grupo_senha = None

        for parte in partes[4:]:
            if "grupo_teste_senha=" in parte:
                grupo_senha = parte.split("=", 1)[1].strip()
                break

        if grupo_senha:
            chave = (ip, grupo_senha)

            if chave not in tentativas_password_spraying:
                tentativas_password_spraying[chave] = []

            tentativas_password_spraying[chave].append(
                (usuario, data_hora)
            )


        if ip not in usuarios_por_ip:
            usuarios_por_ip[ip] = set()

        usuarios_por_ip[ip].add(usuario)

        if ip not in falhas_por_ip:
            falhas_por_ip[ip] = []

        falhas_por_ip[ip].append(data_hora)

        falhas_com_horario.append((usuario, data_hora))

        if usuario not in falhas_por_usuario:
            falhas_por_usuario[usuario] = 0

        falhas_por_usuario[usuario] += 1

print("\nANALISE DE PASSWORD SPRAYING")

for (ip, grupo_senha), tentativas in tentativas_password_spraying.items():

    if detectar_password_spraying(tentativas):
        print(
            f"[ALTO] POSSIVEL PASSWORD SPRAYING SIMULADO: IP {ip} "
            f"apresentou o mesmo marcador de teste em "
            f"3 ou mais contas diferentes "
            f"em uma janela de 5 minutos."
        )
        print(
            "OBSERVACAO: o marcador simula o uso de uma mesma senha; "
            "nao comprova o uso de uma senha real."
        )
        print(
            f"MITRE ATT&CK: {MITRE_PASSWORD_SPRAYING} "
            "- Password Spraying"
        )
        print("Tatica: Credential Access")

print("RELATORIO DE FALHAS DE LOGIN")

for usuario, quantidade in falhas_por_usuario.items():
    print(f"Usuario: {usuario} | Falhas: {quantidade}")

print("\nCLASSIFICACAO DE SEVERIDADE")
print("\nANALISE DE HORARIOS INCOMUNS")

for evento in eventos:
    if "LOGIN_FAILED" in evento:
        partes = evento.strip().split("|")

        if len(partes) < 4:
            continue

        usuario = partes[2].split("=")[1].strip()
        ip = partes[3].split("=")[1].strip()

        horario = datetime.strptime(
            partes[0].strip(), "%Y-%m-%d %H:%M:%S"
        )

        hora = horario.hour

        if hora >= 22 or hora < 6:
            ips_horario_incomum.add(ip)

            print(
                f"[MEDIO] Horario incomum: usuario {usuario} "
                f"IP {ip} as {horario.strftime('%H:%M:%S')}"
            )

# ALERTA DE FORCA BRUTA POR IP
for ip, horarios in falhas_por_ip.items():

    if detectar_forca_bruta(horarios):
        ips_forca_bruta.add(ip)

        print(f"MITRE ATT&CK: {MITRE_BRUTE_FORCE} - Brute Force")
        print("Tatica: Credential Access")

        print(
            f"[ALTO] POSSIVEL FORCA BRUTA: IP {ip} "
            f"realizou 10 ou mais tentativas "
            f"em uma janela de 5 minutos!"
        )

# ALERTA ALTO: mesmo IP tentando acessar 3 ou mais contas
for ip, usuarios in usuarios_por_ip.items():
    if len(usuarios) >= 3:
        ips_multiplas_contas.add(ip)
        print(
            f"[ALTO] IP {ip} tentou acessar "
            f"{len(usuarios)} contas diferentes!"
        )

# CLASSIFICACAO DE SEVERIDADE POR USUARIO
for usuario in falhas_por_usuario:

    horarios = [
        horario for nome, horario in falhas_com_horario
        if nome == usuario
    ]

    classificacao = classificar_falhas_usuario(horarios)

    if classificacao == "MEDIO":
        print(
            f"[MEDIO] Usuario {usuario}: "
            f"5 ou mais falhas em uma janela de 5 minutos!"
        )
    else:
        print(
            f"[BAIXO] Usuario {usuario}: "
            f"{falhas_por_usuario[usuario]} falha(s) de login."
        )

print("\nANALISE DE INCIDENTES CORRELACIONADOS")

incidente_detectado = False

for ip, registros in eventos_por_ip.items():

    if detectar_incidente_correlacionado(registros):
        incidente_detectado = True

        print(
            f"[CRITICO] INCIDENTE CORRELACIONADO: IP {ip}"
        )
        print(
            "Indicadores na mesma janela de 5 minutos:"
        )
        print("- 10 ou mais tentativas de login")
        print("- 3 ou mais contas diferentes")
        print("- Tentativa em horario incomum")

if not incidente_detectado:
    print(
        "[INFO] Nenhum incidente critico correlacionado foi identificado."
    )
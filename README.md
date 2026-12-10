# A0Z Security Lab

Laboratório educacional de Segurança da Informação desenvolvido em Python e Flask, com foco em autenticação, registro de eventos, análise de logs e identificação de comportamentos suspeitos.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white">
  <img src="https://img.shields.io/badge/Security%20Lab-6A5ACD?style=for-the-badge">
  <img src="https://img.shields.io/badge/Tests-Passing-2E8B57?style=for-the-badge">
</p>

## Sobre o projeto

O **A0Z Security Lab** é um laboratório local desenvolvido para estudar conceitos de Segurança Web e Segurança da Informação em um ambiente controlado.

O projeto começou como uma aplicação Web de autenticação simulada e evoluiu para um laboratório de análise de eventos de segurança.

Atualmente, possui uma aplicação Flask que registra eventos de autenticação e ferramentas em Python que analisam os registros, identificam padrões suspeitos e aplicam regras de detecção.

O desenvolvimento tem como objetivo aprofundar conhecimentos relacionados à rotina de um profissional de SOC (Security Operations Center).

## Objetivos

- Desenvolver e analisar uma aplicação Web local.
- Implementar autenticação no servidor.
- Registrar eventos de autenticação.
- Desenvolver um analisador de logs em Python.
- Identificar comportamentos suspeitos.
- Detectar padrões associados à força bruta e Password Spraying.
- Classificar eventos por severidade.
- Correlacionar eventos de segurança.
- Criar testes automatizados para validar regras de detecção.
- Documentar análises, vulnerabilidades, correções e resultados.

## Tecnologias utilizadas

- Python 3.14.10
- Flask 3.1.3
- pytest 9.2.0
- unittest
- HTML5
- CSS3
- JavaScript
- Git
- GitHub

## Arquitetura do projeto

O laboratório está organizado em três componentes principais.

### 1. Aplicação Web

Desenvolvida com Python e Flask.

Responsabilidades:

- Receber solicitações de autenticação.
- Validar credenciais no servidor.
- Gerenciar sessões.
- Registrar eventos de login e logout.
- Retornar respostas à interface Web.

As credenciais são fornecidas por variáveis de ambiente e não ficam definidas diretamente no JavaScript.

### 2. Registro de eventos

Os eventos são armazenados em:

`logs/eventos.log`

Os registros incluem:

- Data e horário.
- Tipo do evento.
- Usuário.
- Endereço IP.
- Marcador de teste opcional para simulações de Password Spraying.

As senhas digitadas não são registradas nos logs.

### 3. Analisador de segurança

Desenvolvido em Python, processa os registros de falhas de autenticação e aplica regras para identificar padrões suspeitos.

Os principais arquivos são:

- `analisador.py`: leitura, processamento e análise dos eventos.
- `regras.py`: implementação das funções de detecção e classificação.

## Funcionalidades implementadas

### Autenticação

- Login local.
- Validação de credenciais no servidor Flask.
- Utilização de variáveis de ambiente.
- Gerenciamento de sessão.
- Registro de autenticações bem-sucedidas.
- Registro de tentativas malsucedidas.
- Registro de logout.

### Análise de logs

O analisador processa os registros de falhas de login (`LOGIN_FAILED`) no formato atualmente reconhecido.

**Força bruta (Brute Force)**

Identifica 10 ou mais tentativas de falha associadas ao mesmo IP dentro de uma janela de cinco minutos.

**Password Spraying**

Identifica tentativas contra três ou mais contas diferentes dentro de uma janela de cinco minutos, agrupadas pelo IP e por um marcador de teste (`grupo_teste_senha`).

O marcador representa uma simulação do uso de uma mesma senha. Ele não comprova que uma senha real foi utilizada.

**Horários incomuns**

Identifica falhas de autenticação realizadas antes das 06h ou a partir das 22h.

**Múltiplas contas**

Identifica IPs associados a tentativas de falha contra três ou mais contas diferentes ao longo dos registros analisados.

Essa regra considera o histórico disponível, não uma janela temporal de cinco minutos.

**Classificação de severidade**

Classifica as falhas de autenticação de cada usuário:

- BAIXO: menos de cinco falhas dentro da janela de cinco minutos.
- MEDIO: cinco ou mais falhas dentro da janela de cinco minutos.

**Correlação de incidentes**

Procura a ocorrência simultânea dos seguintes indicadores:

- Dez ou mais falhas de autenticação.
- Três ou mais contas diferentes.
- Pelo menos uma falha em horário incomum.
- Eventos dentro de uma janela de cinco minutos.

A correlação é realizada considerando os registros agrupados por endereço IP.

## MITRE ATT&CK

O laboratório utiliza referências da matriz MITRE ATT&CK para contextualizar as técnicas estudadas:

- T1110 — Brute Force.
- T1110.003 — Password Spraying.
- Tática: Credential Access.

## Estrutura do projeto

```text
a0z-security-lab/
│
├── app.py
├── README.md
├── .gitignore
│
├── docs/
│   ├── evidencias/
│   │   └── EVD-001-testes-autenticacao.md
│   ├── relatorios/
│   │   └── REL-001-relatorio-tecnico.md
│   └── specs/
│       ├── SPEC-001.md
│       ├── plan.md
│       └── tasks.md
│
├── ferramentas/
│   └── src/
│       ├── index.html
│       ├── style.css
│       ├── script.js
│       ├── analisador.py
│       └── regras.py
│
├── logs/
│   └── eventos.log
│
├── testes/
│   ├── test_analisador.py
│   └── test_correlacao.py
│
└── vulnerabilidades/
    └── VUL-001-autenticacao-client-side.md
```

## Testes automatizados

Os testes foram escritos utilizando `unittest` e executados com `pytest`.

A suíte verifica:

- Detecção de força bruta.
- Limites de tentativas.
- Detecção de Password Spraying.
- Identificação de contas diferentes.
- Respeito à janela de cinco minutos.
- Classificação de severidade.
- Identificação de incidentes correlacionados.

### Execução

```bash
python -m pytest -v
```

**Resultado da execução em 07/12/2026:**

- 14 testes coletados.
- 14 aprovados.
- Nenhuma falha.
- Tempo de execução: 0,14 segundo.

**Validação técnica:** os testes de correlação importam e executam diretamente a função `detectar_incidente_correlacionado()` implementada em `regras.py`, verificando cenários positivos e negativos.

## Como executar o laboratório

### 1. Criar o ambiente virtual

```bash
python -m venv .venv
```

### 2. Ativar o ambiente virtual

Git Bash:

```bash
source .venv/Scripts/activate
```

PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Instalar as dependências

```bash
python -m pip install Flask pytest
```

### 4. Configurar as variáveis de ambiente

Exemplo para Git Bash:

```bash
export A0Z_LAB_USER="operador"
export A0Z_LAB_PASSWORD="defina_uma_senha_ficticia_segura"
export FLASK_SECRET_KEY="$(python -c 'import secrets; print(secrets.token_hex(32))')"
```

Utilize somente credenciais fictícias e mantenha os valores fora do repositório.

A variável `FLASK_SECRET_KEY` fornece a chave de assinatura das sessões. Se não for definida, a aplicação gera uma chave aleatória ao iniciar.

### 5. Executar a aplicação Web

```bash
python app.py
```

A aplicação estará disponível localmente em:

`http://127.0.0.1:5000`

### 6. Executar o analisador

Em outro terminal, com o ambiente virtual ativado:

```bash
python ferramentas/src/analisador.py
```

O analisador processa os registros reconhecidos em `logs/eventos.log` e apresenta os resultados no terminal.

### 7. Executar os testes

```bash
python -m pytest -v
```

## Ambiente de desenvolvimento

- Sistema operacional: Windows 11 Pro.
- Linguagem principal: Python.
- Versão Python: 3.14.10.
- Framework Web: Flask 3.1.3.
- Testes: pytest 9.2.0 e unittest.
- Editor: Visual Studio Code.
- Ambiente virtual: `.venv`.
- Controle de versão: Git e GitHub.

## Limitações do laboratório

O A0Z Security Lab possui finalidade exclusivamente educacional e funciona localmente.

- Não é um SIEM de produção.
- Não realiza monitoramento contínuo.
- Não possui integração com infraestrutura corporativa.
- A análise depende dos registros existentes no arquivo de log.
- O analisador processa apenas registros de falha de login no formato atual.
- Registros antigos sem endereço IP não são processados pelo analisador atual.
- A detecção de Password Spraying depende de marcadores de teste.
- A identificação de múltiplas contas por IP considera o histórico, sem janela temporal.
- As regras de detecção são simplificadas para fins de aprendizagem.

Nenhum sistema de terceiros é alvo deste laboratório.

## Próximas evoluções

- Aprimorar a cobertura dos testes automatizados.
- Melhorar a documentação técnica das regras de detecção.
- Desenvolver relatórios de incidentes.
- Criar um dashboard de segurança.
- Implementar monitoramento contínuo.
- Integrar o laboratório ao Wazuh.
- Aprofundar a análise e correlação de eventos.

## Autor

Projeto independente desenvolvido para estudos práticos de Segurança da Informação, Segurança Web e análise de eventos de segurança.

**A0Z Security Lab — Laboratório educacional de cibersegurança.**

## Evidências visuais

<table>
  <tr>
    <td align="center">
      <strong>1. Tela de Login</strong><br>
      <img src="docs/evidencias/evidencias/login-a0z.png" width="100%">
    </td>
    <td align="center">
      <strong>2. Painel do Operador</strong><br>
      <img src="docs/evidencias/evidencias/painel-operador.png" width="100%">
    </td>
  </tr>
  <tr>
    <td align="center">
      <strong>3. Análise de Logs</strong><br>
      <img src="docs/evidencias/evidencias/analise-de-logs.png" width="100%">
    </td>
    <td align="center">
      <strong>4. Testes Automatizados</strong><br>
      <img src="docs/evidencias/evidencias/testes-automatizados.png" width="100%">
    </td>
  </tr>
</table>

**Resultado:** 14 testes aprovados, sem falhas.


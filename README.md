# A0Z Security Lab

Laboratório educacional de Segurança da Informação e Segurança Web, desenvolvido em Python e Flask para estudar autenticação, registro de eventos, análise de logs e identificação de comportamentos suspeitos.

## Sobre o projeto

O **A0Z Security Lab** é um laboratório local desenvolvido para praticar conceitos de desenvolvimento Web e cibersegurança em um ambiente controlado.

O projeto simula uma aplicação de autenticação e registra eventos de login para posterior análise por meio de um analisador desenvolvido em Python.

O objetivo é estudar atividades relacionadas à rotina de um profissional de Segurança da Informação, especialmente conceitos aplicados ao monitoramento e à análise de eventos de segurança (SOC).

## Objetivos

- Desenvolver uma aplicação Web local.
- Implementar autenticação simulada.
- Registrar eventos de autenticação.
- Analisar logs de segurança.
- Identificar tentativas suspeitas de acesso.
- Detectar comportamentos associados a ataques de força bruta e Password Spraying.
- Classificar eventos por severidade.
- Correlacionar indicadores de segurança.
- Criar testes automatizados para validar as regras de detecção.
- Documentar os resultados e as evidências.

## Tecnologias utilizadas

- Python
- Flask
- HTML5
- CSS3
- JavaScript
- Git
- GitHub
- Unittest

## Arquitetura do projeto

O laboratório possui três componentes principais:

**1. Aplicação Web**

Desenvolvida com Flask, permite simular autenticações e registrar eventos de sucesso, falha e logout.

**2. Registro de eventos**

Os eventos são armazenados no arquivo `logs/eventos.log`, contendo informações como data, horário, tipo de evento, usuário e endereço IP.

As senhas digitadas não são registradas nos logs.

**3. Analisador de segurança**

Desenvolvido em Python, processa os registros e procura padrões que possam indicar atividades suspeitas.

## Funcionalidades implementadas

### Autenticação simulada

- Login local.
- Validação de credenciais fictícias.
- Registro de autenticações bem-sucedidas.
- Registro de tentativas malsucedidas.
- Registro de logout.

### Análise de eventos

O analisador identifica:

**Força bruta (Brute Force)**

Identifica 10 ou mais tentativas de falha dentro de uma janela de cinco minutos.

**Password Spraying**

Identifica tentativas contra três ou mais contas diferentes dentro de uma janela de cinco minutos, utilizando um marcador de teste que simula o uso de uma mesma senha.

**Horários incomuns**

Identifica tentativas realizadas antes das 06h ou a partir das 22h.

**Múltiplas contas**

Identifica endereços IP associados a tentativas contra três ou mais contas.

**Classificação de severidade**

Classifica as falhas de autenticação de um usuário como:

- BAIXO: menos de cinco falhas na janela de cinco minutos.
- MEDIO: cinco ou mais falhas na janela de cinco minutos.

**Correlação de incidentes**

Procura a ocorrência simultânea dos seguintes indicadores na mesma janela de cinco minutos:

- Dez ou mais tentativas.
- Três ou mais contas diferentes.
- Pelo menos uma tentativa em horário incomum.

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
│
├── docs/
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
```

## Testes automatizados

O projeto utiliza a biblioteca `unittest` do Python para validar as regras de detecção.

Os testes verificam:

- Detecção de força bruta.
- Limites de tentativas.
- Detecção de Password Spraying.
- Identificação de contas diferentes.
- Respeito à janela de cinco minutos.
- Classificação de severidade.
- Identificação de incidentes correlacionados.

Execução dos testes:

```powershell
python -m unittest discover -s testes -v
```

**Resultado registrado em 25/11/2026:** 10 testes executados com sucesso.

## Como executar o laboratório

### 1. Criar o ambiente virtual

```powershell
python -m venv .venv
```

### 2. Ativar o ambiente virtual

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Instalar o Flask

```powershell
python -m pip install Flask
```

### 4. Executar a aplicação Web

```powershell
python app.py
```

A aplicação estará disponível localmente em:

```text
http://127.0.0.1:5000
```

### 5. Executar o analisador

Com a aplicação encerrada ou em outro terminal, execute:

```powershell
python ferramentas\src\analisador.py
```

### 6. Executar os testes

```powershell
python -m unittest discover -s testes -v
```

## Ambiente de desenvolvimento

- Sistema operacional: Windows.
- Editor: Visual Studio Code.
- Linguagem principal: Python.
- Ambiente virtual: `.venv`.
- Aplicação executada localmente.

## Limitações do laboratório

Este projeto possui finalidade exclusivamente educacional.

- Não representa um SIEM de produção.
- Não realiza monitoramento contínuo.
- Não possui integração com infraestrutura corporativa.
- Os alertas são produzidos a partir de regras locais.
- O Password Spraying utiliza marcadores de teste, não comprovando o uso de senhas reais.
- Os critérios de detecção são regras simplificadas para fins de aprendizagem.

## Próximos objetivos

Possíveis evoluções futuras:

- Monitoramento contínuo de eventos.
- Sistema de alertas automáticos.
- Dashboard de segurança.
- Geração de relatórios de incidentes.
- Integração com ferramentas como Wazuh.
- Aprimoramento das regras de detecção.

## Autor

Projeto independente desenvolvido para estudos práticos de Segurança da Informação, desenvolvimento Web e análise de eventos de segurança.

**A0Z Security Lab — Laboratório educacional de cibersegurança.**
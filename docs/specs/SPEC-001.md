# SPEC-001 — A0Z Security Lab

## 1. Identificação do projeto

**Nome:** A0Z Security Lab
**Categoria:** Laboratório educacional de Segurança da Informação
**Área de estudo:** Segurança Web, análise de logs e detecção de eventos
**Foco de aprendizagem:** SOC (Security Operations Center)
**Ambiente:** Local e controlado
**Status:** Em desenvolvimento

## 2. Objetivo

Desenvolver e evoluir um laboratório local de Segurança da Informação para estudar mecanismos de autenticação, registro de eventos, análise de logs e identificação de comportamentos suspeitos.

O projeto permite praticar conceitos relacionados à segurança de aplicações Web e à análise de eventos de segurança, utilizando Python, Flask e regras de detecção implementadas em código.

## 3. Histórico e evolução

O A0Z Security Lab começou como uma aplicação Web educacional com interface de login, autenticação simulada e área restrita.

Durante sua evolução, a autenticação passou a ser processada no servidor utilizando Flask. Foram incorporados mecanismos de sessão, registro de eventos e ferramentas em Python para análise de logs.

Posteriormente, foram implementadas regras para identificar padrões associados a força bruta, Password Spraying, horários incomuns e correlação de eventos.

A evolução transformou o projeto de uma aplicação Web inicial em um laboratório de estudo de conceitos aplicados à análise de segurança e à rotina de SOC.

## 4. Escopo atual

O laboratório contempla:

- Aplicação Web local com Flask.
- Interface de autenticação utilizando HTML, CSS e JavaScript.
- Processamento de autenticação no servidor.
- Gerenciamento de sessões.
- Registro de eventos de autenticação.
- Armazenamento de eventos em arquivo de log.
- Análise de registros utilizando Python.
- Identificação de padrões suspeitos.
- Classificação de eventos por severidade.
- Correlação de eventos por endereço IP.
- Testes automatizados das regras de detecção.
- Documentação técnica e registro de evidências.

## 5. Fora do escopo

O projeto não tem como objetivo:

- Testar sistemas de terceiros sem autorização.
- Realizar ataques contra ambientes reais.
- Coletar credenciais de usuários reais.
- Utilizar informações pessoais reais.
- Executar atividades fora do ambiente controlado.
- Substituir uma plataforma SIEM de produção.

## 6. Tecnologias utilizadas

### Aplicação e análise

- Python 3.14.10
- Flask 3.1.3
- HTML5
- CSS3
- JavaScript

### Testes

- unittest
- pytest 9.2.0

### Desenvolvimento e documentação

- Git
- GitHub
- Markdown
- Visual Studio Code

## 7. Arquitetura atual

### 7.1 Aplicação Web

Responsável por receber solicitações de autenticação e gerenciar o acesso ao ambiente de laboratório.

Principais responsabilidades:

- Receber dados de login.
- Validar os campos recebidos.
- Verificar credenciais configuradas por variáveis de ambiente.
- Criar e encerrar sessões.
- Registrar eventos de autenticação.

### 7.2 Registro de eventos

Os eventos são armazenados no arquivo:

`logs/eventos.log`

Os registros incluem informações como:

- Data e horário.
- Tipo de evento.
- Usuário associado.
- Endereço IP.
- Marcador opcional de grupo de teste.

As senhas digitadas não são registradas.

### 7.3 Analisador de logs

Implementado em Python, o analisador interpreta os registros existentes e aplica regras para identificar comportamentos suspeitos.

O processamento atual é executado sob demanda, mediante execução do analisador.

### 7.4 Módulo de regras

O arquivo `ferramentas/src/regras.py` concentra as funções responsáveis por:

- Detecção de força bruta;
- Detecção de Password Spraying;
- Classificação de falhas por usuário;
- Detecção de incidentes correlacionados.

A identificação de horários incomuns e de múltiplas contas associadas ao mesmo IP é realizada diretamente pelo `analisador.py`.

## 8. Regras de detecção implementadas

### 8.1 Força bruta (Brute Force)

Identifica dez ou mais falhas de autenticação associadas ao mesmo endereço IP dentro de uma janela de cinco minutos.

### 8.2 Password Spraying

Identifica tentativas distribuídas entre três ou mais contas distintas dentro de uma janela de cinco minutos, considerando o agrupamento por IP e marcador de grupo de teste.

### 8.3 Classificação de severidade por usuário

Classifica como:

- **MEDIO:** cinco ou mais falhas do mesmo usuário dentro de cinco minutos.
- **BAIXO:** quando o limite de falhas dentro da janela não é atingido.

### 8.4 Horários incomuns

Identifica falhas de autenticação registradas antes das 06h ou a partir das 22h.

### 8.5 Múltiplas contas por IP

Identifica endereços IP associados a três ou mais contas distintas nos registros analisados.

Essa regra considera o histórico processado, sem limitar a associação a uma janela temporal.

### 8.6 Correlação de eventos

Identifica uma possível ocorrência correlacionada quando são encontrados, no mesmo endereço IP e dentro de cinco minutos:

- Dez ou mais eventos.
- Três ou mais contas distintas.
- Pelo menos um evento em horário incomum.

## 9. Requisitos funcionais

- **RF-001:** apresentar uma interface de autenticação.
- **RF-002:** receber usuário e senha.
- **RF-003:** validar os dados recebidos.
- **RF-004:** processar autenticação no servidor.
- **RF-005:** informar o resultado da autenticação.
- **RF-006:** controlar o acesso por sessão.
- **RF-007:** permitir encerramento da sessão.
- **RF-008:** registrar eventos de autenticação.
- **RF-009:** analisar registros armazenados.
- **RF-010:** identificar padrões associados à força bruta.
- **RF-011:** identificar padrões associados ao Password Spraying.
- **RF-012:** identificar horários incomuns.
- **RF-013:** identificar múltiplas contas associadas a um IP.
- **RF-014:** classificar eventos por severidade.
- **RF-015:** correlacionar eventos de segurança.

## 10. Requisitos de segurança

- **RS-001:** validar os dados recebidos pelo servidor.
- **RS-002:** controlar o acesso à área restrita por sessão.
- **RS-003:** manter credenciais de laboratório em variáveis de ambiente.
- **RS-004:** não registrar senhas nos arquivos de log.
- **RS-005:** utilizar dados fictícios no ambiente de testes.
- **RS-006:** limitar o tamanho dos campos de entrada.
- **RS-007:** manter o ambiente restrito ao uso educacional e controlado.

## 11. Requisitos não funcionais

- **RNF-001:** permitir execução local.
- **RNF-002:** manter separação entre interface, aplicação e ferramentas de análise.
- **RNF-003:** manter organização dos arquivos.
- **RNF-004:** permitir execução dos testes automatizados.
- **RNF-005:** manter documentação técnica atualizada.
- **RNF-006:** utilizar exclusivamente dados fictícios ou de laboratório.
- **RNF-007:** manter compatibilidade com navegadores Web modernos.
- **RNF-008:** permitir adaptação da interface a diferentes tamanhos de tela.

## 12. Estrutura atual do projeto

```text
a0z-security-lab/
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
├── vulnerabilidades/
│   └── VUL-001-autenticacao-client-side.md
│
├── app.py
├── .gitignore
└── README.md
```

## 13. Validação e testes

Em 05/12/2026, foram executados dez testes automatizados, com resultado de dez testes aprovados.

Os testes contemplaram:

- Detecção de força bruta.
- Detecção de Password Spraying.
- Classificação de severidade.
- Cenário positivo de correlação de eventos.

**Observação técnica:** o teste de correlação ainda precisa ser aprimorado para importar diretamente a função original de `regras.py`, evitando manter uma implementação duplicada no arquivo de teste.

Também foram realizados testes manuais de autenticação válida, rejeição de credenciais inválidas e encerramento de sessão.

## 14. Limitações conhecidas

- O analisador funciona sob demanda, não em monitoramento contínuo.
- A análise depende do formato dos registros armazenados.
- Registros antigos sem endereço IP não são processados pelo analisador atual.
- A detecção de Password Spraying depende do marcador de grupo de teste.
- A regra de múltiplas contas por IP considera o histórico completo, sem janela temporal.
- Não há mecanismo de bloqueio automático de contas ou limitação de tentativas de login.
- A cobertura dos testes de correlação precisa ser aprimorada.

## 15. Evoluções planejadas

- Aprimorar a cobertura dos testes automatizados.
- Melhorar a padronização e validação dos eventos.
- Desenvolver mecanismos adicionais de correlação.
- Implementar análise mais estruturada dos eventos.
- Estudar integração com Wazuh.
- Evoluir o laboratório para aprofundar conhecimentos em SIEM e SOC.

## 16. Considerações finais

O A0Z Security Lab é um projeto educacional em evolução, desenvolvido para aplicar conhecimentos de Segurança da Informação por meio de implementação prática.

Sua construção permite estudar autenticação, gerenciamento de sessões, registro de eventos, análise de logs, regras de detecção e correlação de eventos em um ambiente controlado.

O projeto documenta tanto as funcionalidades implementadas quanto suas limitações e oportunidades de evolução.

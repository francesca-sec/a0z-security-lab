# SPEC-001 — A0Z Security Lab

## Projeto

Laboratório de Segurança Web

## Status

Em desenvolvimento

## Objetivo

Construir uma aplicação Web em ambiente controlado para estudar desenvolvimento Web e Segurança da Informação, permitindo analisar, identificar, documentar e corrigir vulnerabilidades de forma segura.

## Escopo

O projeto será desenvolvido como um laboratório Web local e controlado.

A aplicação terá inicialmente:

* Interface de login;
* Campos de usuário e senha;
* Autenticação simulada para fins educacionais;
* Área restrita simulada após autenticação;
* JavaScript para comportamento da interface;
* CSS para apresentação visual;
* Documentação técnica das funcionalidades;
* Análise de segurança da aplicação;
* Identificação de vulnerabilidades em ambiente controlado;
* Registro de evidências;
* Recomendações e implementação de correções;
* Relatório técnico final.

## Fora do escopo

O projeto não terá como objetivo:

* Testar sistemas de terceiros;
* Explorar sistemas sem autorização;
* Realizar ataques contra ambientes reais;
* Coletar credenciais de usuários reais;
* Utilizar dados pessoais reais;
* Realizar testes fora do ambiente controlado do laboratório.

## Tecnologias

### Front-end

* HTML5
* CSS3
* JavaScript

### Ambiente

* Desenvolvimento local
* Visual Studio Code
* Navegador Web

### Controle de versão

* Git
* GitHub

### Documentação

* Markdown

## Requisitos Funcionais

### RF-001 — Exibir tela de login

A aplicação deverá apresentar uma interface de login contendo campo de usuário, campo de senha e botão de entrada.

### RF-002 — Receber dados

A aplicação deverá permitir que o usuário informe um nome de usuário e uma senha para a simulação de autenticação.

### RF-003 — Validar campos

A aplicação deverá verificar se os campos obrigatórios foram preenchidos antes de processar o formulário.

### RF-004 — Processar autenticação simulada

A aplicação deverá possuir uma lógica de autenticação simulada, executada exclusivamente para fins educacionais no ambiente local.

### RF-005 — Exibir resultado

A aplicação deverá informar ao usuário se a tentativa de autenticação simulada foi aceita ou rejeitada.

### RF-006 — Área restrita simulada

Após uma autenticação simulada válida, a aplicação deverá apresentar uma área restrita simulada do laboratório.

### RF-007 — Encerramento de acesso

A aplicação deverá permitir o encerramento da sessão simulada e o retorno à tela de login.

## Requisitos de Segurança

### RS-001 — Validação de entrada

A aplicação deverá validar os dados fornecidos pelo usuário antes de processá-los, reduzindo o risco de entradas inválidas ou maliciosas.

### RS-002 — Controle de acesso simulado

A aplicação deverá controlar o acesso à área restrita simulada de acordo com o resultado da autenticação simulada.

## Critérios de Aceitação

### CA-001 — Tela de login

A aplicação deverá apresentar corretamente os campos de usuário, senha e o botão de entrada.

### CA-002 — Validação

A aplicação deverá impedir o processamento do formulário quando os campos obrigatórios não forem preenchidos.

### CA-003 — Autenticação simulada válida

A aplicação deverá permitir o acesso à área restrita simulada quando forem utilizados os dados de autenticação definidos pelo laboratório.

### CA-004 — Autenticação simulada inválida

A aplicação deverá rejeitar uma tentativa de autenticação simulada com dados inválidos.

### CA-005 — Controle de acesso simulado

A área restrita simulada deverá ser apresentada somente após uma autenticação simulada válida.

### CA-006 — Encerramento

O usuário deverá conseguir encerrar a sessão simulada e retornar à tela de login.

### CA-007 — Tratamento seguro de entrada

Os dados fornecidos pelo usuário deverão ser tratados de acordo com os requisitos de segurança definidos nesta especificação.

## Requisitos Não Funcionais

### RNF-001 — Execução local

A aplicação deverá ser executável em ambiente local para fins de desenvolvimento e testes.

### RNF-002 — Compatibilidade

A aplicação deverá funcionar em navegadores Web modernos.

### RNF-003 — Separação de responsabilidades

HTML, CSS e JavaScript deverão permanecer organizados em arquivos separados.

### RNF-004 — Responsividade

A interface deverá adaptar-se adequadamente a diferentes tamanhos de tela.

### RNF-005 — Organização

O código e a documentação deverão manter uma estrutura organizada e compreensível.

### RNF-006 — Dados de laboratório

O projeto deverá utilizar exclusivamente dados fictícios ou de laboratório, sem utilização de informações pessoais reais.

## Estrutura do Projeto

### Aplicacao Web

A aplicacao mantem a separacao entre estrutura, apresentacao e comportamento.

```text
a0z-security-lab/

├── ferramentas/
│   └── src/
│       ├── index.html
│       ├── style.css
│       └── script.js
```

### Documentação e evidências

Os arquivos relacionados à especificação, evidências e relatórios deverão permanecer organizados em suas respectivas áreas.

```text
a0z-security-lab/

├── docs/
│   ├── evidencias/
│   ├── relatorios/
│   └── specs/
```
a0z-security-lab/

├── estudos/
│   ├── fundamentos/
│   ├── linux/
│   ├── redes/
│   └── seguranca/

a0z-security-lab/

├── vulnerabilidades/

a0z-security-lab/

└── README.md

### Organização

Os arquivos relacionados ao desenvolvimento da aplicação deverão permanecer separados dos arquivos de documentação, evidências e relatórios.

A aplicação, a documentação e as evidências deverão ser mantidas organizadas para facilitar manutenção, testes, análise e posterior publicação no GitHub.

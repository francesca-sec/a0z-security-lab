# EVD-001 — Testes de Autenticacao

## Identificacao

- ID: EVD-001
- Projeto: A0Z Security Lab
- Ambiente: Laboratorio local
- Data: [25/08/2026]
- Status: Concluida

## Objetivo

Registrar os resultados dos testes realizados na autenticacao simulada da aplicacao.

## Testes realizados

### TEST-001 — Campos vazios

Entrada:

- Usuario: vazio
- Senha: vazia

Resultado esperado:

A aplicacao deve impedir o processamento.

Resultado obtido:

`Preencha usuario e senha.`

Status:

APROVADO

---

### TEST-002 — Entrada acima do limite

Entrada:

- Usuario: mais de 50 caracteres
- Senha: teste

Resultado esperado:

A aplicacao deve rejeitar a entrada.

Resultado obtido:

`Dados de entrada invalidos.`

Status:

APROVADO

---

### TEST-003 — Credenciais invalidas

Entrada:

- Usuario: teste
- Senha: senhaerrada

Resultado esperado:

A autenticacao deve ser rejeitada.

Resultado obtido:

`Autenticacao rejeitada.`

Status:

APROVADO

---

### TEST-004 — Credenciais validas

Entrada:

- Usuário: operador
- Senha: [CREDENCIAL FICTÍCIA REMOVIDA]

Resultado esperado:

A autenticacao deve ser aceita e a area restrita deve ser apresentada.

Resultado obtido:

`Autenticacao aceita.`

A area restrita foi apresentada.

Status:

APROVADO

---

### TEST-005 — Encerramento da sessao

Acao:

Clique no botao `SAIR`.

Resultado esperado:

A area restrita deve desaparecer e a sessao simulada deve ser encerrada.

Resultado obtido:

A area restrita desapareceu, o formulario foi limpo e a mensagem `Sessao encerrada.` foi apresentada.

Status:

APROVADO

## Resultado geral

Todos os testes registrados nesta evidencia foram executados com resultado aprovado.

## Observacao

Os testes foram realizados exclusivamente no ambiente controlado do A0Z Security Lab utilizando dados ficticios.

As credenciais anteriormente definidas diretamente no JavaScript
foram removidas da versão pública do projeto.

A evidência da vulnerabilidade foi preservada sem divulgar os
valores utilizados no laboratório.
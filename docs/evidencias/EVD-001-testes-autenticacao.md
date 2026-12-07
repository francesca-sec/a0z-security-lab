# EVD-001 — Testes de Autenticação

## 1. Identificação

- ID: EVD-001
- Projeto: A0Z Security Lab
- Ambiente: Laboratório local controlado
- Data registrada na evidência original: 25/08/2026
- Data da revisão documental: 05/12/2026
- Status: Concluída

## 2. Objetivo

Registrar os resultados dos testes funcionais de autenticação da aplicação, incluindo validação de entradas, rejeição de credenciais inválidas, acesso autorizado e encerramento da sessão.

## 3. Ambiente de teste

A aplicação utiliza:

- Python e Flask no servidor.
- HTML, CSS e JavaScript na interface.
- Validação de credenciais no servidor.
- Variáveis de ambiente para configuração das credenciais.
- Sessões para controlar o acesso à área restrita.
- Registro de eventos de autenticação em arquivo de log.

Os testes foram realizados exclusivamente no ambiente local do laboratório, utilizando dados fictícios.

## 4. Testes realizados

### TEST-001 — Campos vazios

**Entrada:**
- Usuário: vazio
- Senha: vazia

**Resultado esperado:**

A aplicação deve impedir o processamento.

**Resultado registrado:**

`Preencha usuario e senha.`

**Status:** APROVADO

---

### TEST-002 — Entrada acima do limite

**Entrada:**
- Usuário: mais de 50 caracteres
- Senha: teste

**Resultado esperado:**

A aplicação deve rejeitar a entrada.

**Resultado registrado:**

`Dados de entrada invalidos.`

**Status:** APROVADO

---

### TEST-003 — Credenciais inválidas

**Entrada:**
- Usuário: teste
- Senha: senha incorreta

**Resultado esperado:**

A autenticação deve ser rejeitada.

**Resultado obtido:**

- A autenticação foi rejeitada.
- A aplicação retornou HTTP 401.

**Status:** APROVADO

---

### TEST-004 — Credenciais válidas

**Entrada:**
- Usuário: operador
- Senha: credencial fictícia configurada no ambiente local.

**Resultado esperado:**

A autenticação deve ser aceita e a área restrita deve ser apresentada.

**Resultado obtido:**

- A autenticação foi aceita.
- O Painel do Operador foi apresentado.
- A sessão foi estabelecida.

**Status:** APROVADO

---

### TEST-005 — Encerramento da sessão

**Ação:**

Clique no botão `SAIR`.

**Resultado esperado:**

A área restrita deve desaparecer e a sessão deve ser encerrada.

**Resultado obtido:**

- A área restrita desapareceu.
- O formulário foi limpo.
- A sessão foi encerrada.

**Status:** APROVADO

## 5. Resultado geral

Os cinco cenários funcionais registrados nesta evidência possuem resultado aprovado.

Os testes confirmam o comportamento esperado da autenticação, da rejeição de credenciais inválidas, do acesso autorizado e do encerramento da sessão no ambiente controlado.

## 6. Observações de segurança

- As credenciais não são armazenadas diretamente no JavaScript.
- A validação das credenciais é realizada no servidor Flask.
- As credenciais são configuradas por variáveis de ambiente.
- Os registros de autenticação são armazenados em arquivo de log.
- Os testes utilizam dados fictícios.
- Nenhuma senha real deve ser incluída nesta evidência ou publicada no repositório.

## 7. Limitação do registro

Esta evidência documenta os testes funcionais de autenticação.

Os testes automatizados das regras de detecção e da análise de logs são documentados separadamente.

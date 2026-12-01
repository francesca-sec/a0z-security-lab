# VUL-001 — Autenticacao realizada no lado do cliente

## Identificacao

- ID: VUL-001
- Categoria: Autenticacao
- Severidade: Alta
- Status: Identificada
- Ambiente: Laboratorio local
- Projeto: A0Z Security Lab

## Descricao

A aplicacao realiza a autenticacao simulada utilizando JavaScript executado no navegador.

As credenciais utilizadas pelo laboratorio estao presentes no codigo JavaScript do cliente.

## Evidencia

As credenciais ficticias do laboratorio sao definidas diretamente no arquivo `script.js`.

Exemplo:

```javascript
// Credenciais removidas da documentação pública.
const USUARIO_LAB = "[REMOVIDO]";
const SENHA_LAB = "[REMOVIDO]";
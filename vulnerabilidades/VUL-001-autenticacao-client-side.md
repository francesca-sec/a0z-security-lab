# VUL-001 — Autenticação realizada no lado do cliente

## 1. Identificação

- **ID:** VUL-001
- **Categoria:** Autenticação
- **Severidade original:** Alta
- **Status:** Corrigida e validada funcionalmente
- **Ambiente:** Laboratório local
- **Projeto:** A0Z Security Lab
- **Data da revisão:** 05/12/2026

## 2. Descrição

Na versão inicial, a aplicação realizava a autenticação simulada utilizando JavaScript executado diretamente no navegador.

As credenciais utilizadas pelo laboratório estavam definidas no código JavaScript do cliente, permitindo que qualquer pessoa com acesso à aplicação pudesse inspecionar o código-fonte e visualizar os valores utilizados na autenticação.

Essa implementação demonstrava uma falha de segurança relacionada à validação de credenciais no lado do cliente.

## 3. Evidência técnica

Durante a análise do arquivo `ferramentas/src/script.js`, foi identificada a definição direta das credenciais no código JavaScript.

Os valores originais foram removidos da documentação pública para evitar a exposição de credenciais.

A evidência da vulnerabilidade foi preservada sem divulgar os valores utilizados no laboratório.

## 4. Risco identificado

A disponibilização das credenciais no código executado pelo navegador poderia permitir:

- Visualização das credenciais por meio da inspeção do código-fonte.
- Reprodução dos valores utilizados na autenticação.
- Acesso não autorizado à área restrita da aplicação demonstrativa.

A validação de credenciais não deve depender exclusivamente de código executado no navegador.

## 5. Correção implementada

A implementação foi modificada para transferir a responsabilidade pela autenticação do navegador para o servidor Flask.

As alterações realizadas incluem:

- Remoção das credenciais fixas do arquivo JavaScript.
- Utilização de variáveis de ambiente para fornecer as credenciais ao servidor.
- Implementação da validação de autenticação no Flask.
- Comparação segura das credenciais com `hmac.compare_digest`.
- Comunicação entre o JavaScript e o servidor por meio de requisições HTTP.
- Implementação do gerenciamento de sessões.
- Registro de eventos de autenticação em arquivo de log.
- Registro do endereço IP associado aos eventos.

## 6. Arquivos envolvidos

| Arquivo | Alteração |
|---|---|
| `app.py` | Validação das credenciais no servidor e gerenciamento de sessões |
| `ferramentas/src/script.js` | Remoção da autenticação local no navegador e comunicação com o servidor |
| `ferramentas/src/index.html` | Interface de autenticação |
| `logs/eventos.log` | Registro dos eventos de autenticação |
| `docs/evidencias/EVD-001-testes-autenticacao.md` | Registro dos testes funcionais |

## 7. Validação

A validação foi realizada por meio de análise dos arquivos e testes funcionais.

### 7.1 Análise estática

- Pesquisa da credencial antiga nos arquivos do projeto.
- Verificação da remoção das credenciais fixas do JavaScript.
- Verificação da utilização de variáveis de ambiente no Flask.

**Resultado:** análise realizada.

### 7.2 Testes funcionais

Foram realizados os seguintes testes:

- Inicialização da aplicação Flask.
- Autenticação com credenciais válidas.
- Rejeição de credenciais inválidas.
- Verificação do retorno HTTP 401 na autenticação rejeitada.
- Apresentação do Painel do Operador após autenticação aceita.
- Encerramento da sessão.
- Verificação do registro dos eventos de autenticação.

**Resultado:** testes funcionais aprovados.

A execução confirmou que a autenticação é realizada pelo servidor e que o encerramento da sessão funciona corretamente.

Os resultados estão registrados em:

`docs/evidencias/EVD-001-testes-autenticacao.md`

## 8. Conclusão

A vulnerabilidade VUL-001 foi identificada durante o desenvolvimento do A0Z Security Lab.

A implementação original permitia a exposição das credenciais no código JavaScript executado pelo navegador.

A correção foi realizada transferindo a validação das credenciais para o servidor Flask e removendo os valores fixos dos arquivos publicados.

Os testes funcionais confirmaram o comportamento esperado da autenticação, da rejeição de credenciais inválidas e do encerramento da sessão.

A vulnerabilidade original permanece documentada como parte do histórico de identificação, análise e correção de uma falha de autenticação.

A correção foi validada no ambiente local do laboratório, não representando uma certificação de segurança para produção.

---

**Projeto:** A0Z Security Lab

**Finalidade:** Estudo prático de Segurança da Informação e Segurança Web.

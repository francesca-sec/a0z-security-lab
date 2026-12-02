# VUL-001 — Autenticação realizada no lado do cliente

## 1. Identificação

- **ID:** VUL-001
- **Categoria:** Autenticação
- **Severidade:** Alta
- **Status:** Corrigida no código — validação funcional pendente
- **Ambiente:** Laboratório local
- **Projeto:** A0Z Security Lab

## 2. Descrição

A aplicação realizava a autenticação simulada utilizando JavaScript executado diretamente no navegador.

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

A implementação foi modificada para transferir a responsabilidade pela autenticação para o servidor Flask.

As alterações realizadas incluem:

- Remoção das credenciais fixas do arquivo JavaScript.
- Remoção da senha definida diretamente no `app.py`.
- Utilização de variáveis de ambiente para fornecer as credenciais ao servidor.
- Implementação da validação de autenticação no Flask.
- Comunicação entre o JavaScript e o servidor por meio de requisições HTTP.
- Manutenção do registro de eventos de autenticação.

## 6. Arquivos envolvidos

| Arquivo | Alteração |
|---|---|
| `app.py` | Validação das credenciais no servidor |
| `ferramentas/src/script.js` | Remoção da autenticação local no navegador |
| `ferramentas/src/index.html` | Interface de autenticação mantida |
| `docs/evidencias/EVD-001-testes-autenticacao.md` | Remoção da credencial original da evidência |

## 7. Validação

A verificação está dividida em duas etapas:

**Análise estática**

- Pesquisa da credencial antiga nos arquivos do projeto.
- Verificação da remoção das credenciais fixas do JavaScript.
- Verificação da utilização de variáveis de ambiente no Flask.

**Teste funcional**

- Inicialização da aplicação Flask.
- Verificação do funcionamento do formulário de login.
- Validação de autenticação aceita e rejeitada.
- Verificação do encerramento da sessão.
- Verificação do registro dos eventos.

**Situação:** a análise dos arquivos foi realizada. A validação funcional permanece pendente devido ao bloqueio de execução do Python pelo Controle de Aplicativo do Windows.

## 8. Conclusão

A vulnerabilidade VUL-001 foi identificada durante o desenvolvimento do A0Z Security Lab.

A implementação original permitia a exposição das credenciais no código JavaScript executado pelo navegador.

A correção foi realizada transferindo a validação das credenciais para o servidor Flask e removendo os valores fixos dos arquivos publicados.

A documentação da vulnerabilidade foi mantida como evidência do processo de identificação, análise e correção de uma falha de autenticação.

---

**Projeto:** A0Z Security Lab  
**Finalidade:** Estudo prático de Segurança da Informação e Segurança Web.
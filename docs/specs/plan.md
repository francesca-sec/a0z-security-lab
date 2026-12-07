# Plano de Implementação — A0Z Security Lab

## Referência

- Especificação: SPEC-001
- Projeto: A0Z Security Lab
- Status: Em evolução

## 1. Objetivo do Plano

Registrar o planejamento inicial do laboratório, sua evolução técnica e as próximas etapas de desenvolvimento.

O projeto começou como uma aplicação Web local para estudar segurança da autenticação e evoluiu para um laboratório com Flask, geração de logs, análise de eventos e identificação de padrões suspeitos.

## 2. Planejamento Inicial — Etapas históricas

### Fase 1 — Preparação do projeto
- Confirmar estrutura de diretórios.
- Confirmar arquivos da aplicação.
- Configurar HTML, CSS e JavaScript.
- Confirmar execução local.

### Fase 2 — Construção da interface
- Construir a estrutura HTML.
- Implementar a apresentação visual com CSS.
- Implementar responsividade.
- Validar a interface no navegador.

### Fase 3 — Comportamento da aplicação
- Implementar o comportamento do formulário com JavaScript.
- Implementar validação dos campos.
- Implementar autenticação simulada.
- Implementar área restrita simulada.
- Implementar encerramento da sessão.

### Fase 4 — Segurança
- Revisar validação das entradas.
- Analisar o comportamento da autenticação.
- Analisar o controle de acesso.
- Identificar possíveis vulnerabilidades no ambiente controlado.
- Documentar os resultados.

### Fase 5 — Testes
- Executar os testes definidos pelos critérios de aceitação.
- Registrar resultados.
- Registrar evidências.
- Corrigir problemas encontrados.
- Reexecutar os testes após as correções.

### Fase 6 — Documentação
- Organizar evidências.
- Elaborar relatório técnico.
- Atualizar a documentação do projeto.
- Preparar o projeto para publicação no GitHub.

## 3. Evolução Técnica Implementada

Após o planejamento inicial, o laboratório recebeu novas funcionalidades:

- Implementação do servidor com Python e Flask.
- Autenticação com validação no servidor.
- Gerenciamento de sessão.
- Registro de eventos de autenticação em arquivo de log.
- Identificação do endereço IP nos eventos.
- Criação de analisador de logs em Python.
- Implementação de regras para força bruta.
- Implementação de detecção de Password Spraying com marcador de grupo de teste.
- Classificação de falhas por usuário.
- Identificação de horários incomuns.
- Identificação de múltiplas contas associadas ao mesmo IP.
- Implementação de regra de correlação de eventos.
- Criação de testes automatizados com unittest e execução pelo pytest.

## 4. Próximas Etapas

### Fase 7 — Aprimoramento dos testes
- Fazer o teste de correlação importar a função original de `regras.py`.
- Criar cenários negativos para a correlação.
- Ampliar a cobertura dos testes automatizados.
- Verificar se os testes representam o comportamento real do analisador.

### Fase 8 — Robustez do analisador
- Tratar a ausência do arquivo de log.
- Tratar registros malformados.
- Melhorar a validação dos campos dos eventos.
- Revisar estruturas e variáveis que não são utilizadas.
- Padronizar o tratamento de registros antigos e atuais.

### Fase 9 — Evolução da análise de eventos
- Melhorar a organização dos resultados.
- Aprimorar a correlação de eventos.
- Avaliar a geração de relatórios estruturados.
- Documentar as regras de detecção e suas limitações.

### Fase 10 — Evolução para SIEM
- Estudar os fundamentos de SIEM.
- Avaliar a integração do laboratório com Wazuh.
- Compreender a coleta, normalização e correlação de eventos.
- Desenvolver atividades práticas relacionadas à rotina de um SOC.

## 5. Resultado Esperado

Construir um laboratório de segurança Web documentado e funcional, capaz de registrar eventos de autenticação, analisar logs, identificar padrões suspeitos e evoluir progressivamente para estudos práticos de SIEM e SOC.

O projeto deverá manter evidências, testes, documentação técnica e histórico das decisões de implementação.

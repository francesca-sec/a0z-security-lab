# REL-001 — Relatório Técnico de Segurança

## 1. Identificação

- Projeto: A0Z Security Lab
- Tipo: Laboratório de Segurança Web
- Ambiente: Laboratório local controlado
- Data do relatório original: 25/08/2026
- Data da revisão documental: 05/12/2026
- Status: Em evolução

## 2. Objetivo

Este relatório apresenta a evolução técnica e os resultados da análise de segurança realizada no A0Z Security Lab.

O objetivo é identificar, documentar e corrigir problemas de segurança em uma aplicação Web executada exclusivamente em ambiente local e controlado, além de desenvolver recursos para registro e análise de eventos de autenticação.

## 3. Escopo

A análise contempla:

- Interface Web de autenticação;
- Validação das entradas;
- Autenticação realizada no servidor;
- Gerenciamento de sessões;
- Controle de acesso à área restrita;
- Encerramento da sessão;
- Registro de eventos de autenticação;
- Identificação de endereços IP;
- Análise de logs;
- Detecção de padrões suspeitos;
- Testes funcionais e automatizados.

Os testes foram realizados no ambiente controlado do laboratório, utilizando dados fictícios.

## 4. Vulnerabilidade identificada — VUL-001

### VUL-001 — Autenticação realizada no lado do cliente

Na versão inicial, a aplicação utilizava JavaScript executado no navegador para realizar a autenticação simulada.

As credenciais eram definidas diretamente no código JavaScript do cliente.

Essa abordagem não oferece segurança adequada para autenticação, pois o código executado no navegador pode ser analisado pelo usuário.

A vulnerabilidade foi documentada em:

`vulnerabilidades/VUL-001-autenticacao-client-side.md`

### Evolução da vulnerabilidade

A arquitetura de autenticação foi modificada. A validação das credenciais passou a ser realizada no servidor Flask, em vez de depender exclusivamente do JavaScript no navegador.

A vulnerabilidade original permanece documentada como parte do histórico de desenvolvimento do laboratório.

## 5. Mitigações e melhorias implementadas

A aplicação recebeu as seguintes melhorias:

- Implementação de servidor local com Python e Flask;
- Validação de credenciais no servidor;
- Configuração de credenciais por variáveis de ambiente;
- Comparação de credenciais com `hmac.compare_digest`;
- Gerenciamento de sessões;
- Configuração de atributos de segurança dos cookies de sessão;
- Validação de campos obrigatórios;
- Limitação do tamanho do usuário e da senha;
- Sanitização do nome de usuário registrado nos logs;
- Registro de eventos de autenticação;
- Registro do endereço IP associado aos eventos.

Essas melhorias representam a evolução da arquitetura do laboratório, mas não significam que a aplicação esteja pronta para produção.

## 6. Registro e análise de eventos

Foi implementado um mecanismo de registro de eventos de autenticação em arquivo de log.

O analisador desenvolvido em Python lê os registros e identifica padrões de comportamento.

As regras implementadas incluem:

| Regra | Condição de detecção |
|---|---|
| Força bruta | 10 ou mais falhas por IP em uma janela de 5 minutos |
| Password Spraying | 3 ou mais contas distintas associadas ao mesmo IP e ao mesmo marcador de grupo, dentro de uma janela de 5 minutos |
| Classificação de falhas | 5 ou mais falhas do mesmo usuário em 5 minutos geram classificação MEDIO |
| Horário incomum | Falhas antes das 06h ou a partir das 22h |
| Múltiplas contas | 3 ou mais contas associadas ao mesmo IP no histórico analisado |
| Correlação | 10 ou mais eventos, 3 ou mais contas e pelo menos um horário incomum em uma janela de 5 minutos, agrupados por IP |

A detecção de Password Spraying depende do marcador de grupo de teste presente nos registros. O analisador agrupa as tentativas pelo endereço IP e pelo marcador antes de aplicar a regra de detecção.

As funções de detecção de força bruta, Password Spraying, classificação de falhas e correlação estão implementadas em `regras.py`.

A identificação de horários incomuns e de múltiplas contas associadas ao mesmo IP é realizada diretamente em `analisador.py`.

A identificação de múltiplas contas considera o histórico analisado, sem janela temporal.

## 7. Testes realizados

### 7.1 Testes funcionais de autenticação

Foram registrados cinco cenários:

| Teste | Resultado |
|---|---|
| Campos vazios | APROVADO |
| Entrada acima do limite | APROVADO |
| Credenciais inválidas | APROVADO |
| Credenciais válidas | APROVADO |
| Encerramento da sessão | APROVADO |

Os resultados estão documentados em:

`docs/evidencias/EVD-001-testes-autenticacao.md`

### 7.2 Testes automatizados das regras de detecção

Em 05/12/2026, foram executados dez testes automatizados com unittest, utilizando pytest como executor.

Resultado:

- 10 testes aprovados;
- 0 testes reprovados.

Os testes contemplaram cenários de força bruta, Password Spraying, classificação de falhas e um cenário positivo de correlação.

**Limitação identificada:** o teste de correlação possui uma implementação duplicada da regra no próprio arquivo de teste, em vez de importar diretamente a função original de `regras.py`. Essa inconsistência está pendente de correção.

## 8. Resultados da execução do analisador

Na execução realizada em 05/12/2026, o analisador apresentou alertas relacionados a:

- Password Spraying simulado;
- Tentativa de autenticação em horário incomum;
- Força bruta simulada;
- Múltiplas contas associadas ao mesmo IP.

Não foi identificado incidente crítico de correlação naquela execução.

Os eventos utilizados pertencem ao ambiente local do laboratório. O endereço `127.0.0.1` representa o endereço de loopback local e os registros não representam ataques reais.

## 9. Limitações conhecidas

O laboratório ainda apresenta limitações:

- O analisador funciona sob demanda, sem monitoramento contínuo;
- O processamento depende do formato dos registros;
- Registros antigos sem endereço IP não são processados pelo analisador atual;
- A detecção de Password Spraying depende do marcador de grupo de teste;
- A identificação de múltiplas contas considera todo o histórico, sem janela temporal;
- Não existe bloqueio automático de contas ou endereços IP;
- Não foi implementado rate limiting no endpoint de login;
- O analisador precisa de tratamento para ausência do arquivo de log e registros malformados;
- O teste de correlação precisa ser aprimorado para validar diretamente a função original.

## 10. Evoluções planejadas

As próximas melhorias incluem:

- Aprimorar os testes automatizados;
- Melhorar a validação e o tratamento dos registros;
- Aprimorar a correlação de eventos;
- Organizar os resultados da análise;
- Avaliar a integração com Wazuh;
- Evoluir os estudos práticos relacionados a SIEM e SOC.

## 11. Conclusão

O A0Z Security Lab evoluiu de uma aplicação Web com autenticação simulada no cliente para uma aplicação com servidor Flask, autenticação validada no servidor, gerenciamento de sessões, registro de eventos e análise de logs.

A implementação das regras de detecção permitiu desenvolver atividades práticas relacionadas à identificação de padrões suspeitos de autenticação.

Os testes funcionais e automatizados apresentaram resultados aprovados, embora existam limitações técnicas e melhorias pendentes.

O projeto permanece restrito ao ambiente educacional e controlado, servindo como base para o aprofundamento dos estudos em Segurança da Informação, SIEM e SOC.

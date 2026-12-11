# Templates da FORTRESS

| Campo | Valor |
|---|---|
| ID | TPL-INDEX |
| Versão | 1.0.0-rc.1 |
| Escopo | Índice dos 14 templates operacionais: quando usar, quem preenche, quem aprova e gate/fase |
| Referências | [padrao-modulos.md](../core/padrao-modulos.md#39-templates), [gates.md](../core/gates.md), [autorizacao-mudancas.md](../core/autorizacao-mudancas.md) |

## Regras comuns

- Português do Brasil, Markdown simples. Placeholders em `<...>`.
- Nunca registrar segredos nem dados pessoais reais; exemplos usam `example.com` e os blocos 192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24.
- Estados canônicos: `PASS`, `FAIL`, `PARTIAL`, `NOT_TESTED`, `NOT_APPLICABLE`, `BLOCKED`. Nunca `PASS` sem evidência (`E0` mantém `NOT_TESTED`).
- O agente prepara e recomenda; aprovações de gate, risco, exceção e mudança são humanas.
- Preenchimento de template não é autorização: a autorização é o `AUT-`/[T12](T12-autorizacao-regras-engajamento.md) ou o [T07](T07-aprovacao-mudanca.md) aprovado.

## Índice

| ID | Template | ID gerado | Quando usar | Quem preenche | Quem aprova | Gate / fase |
|---|---|---|---|---|---|---|
| T01 | [Intake do projeto](T01-intake-projeto.md) | `AUT-` (referência) | Início de Projeto/Programa; escopo muda | Agente + solicitante | Solicitante/dono do sistema | `G0` |
| T02 | [Inventário de ativos](T02-inventario-ativos.md) | A-, FD-, ID- (locais) | Descoberta e arquitetura; atualização contínua | Agente + responsável técnico | Arquiteto/líder técnico | `G1`, `G7` |
| T03 | [Modelo de ameaças](T03-modelo-ameacas.md) | TH-, AB- (locais) | Antes de construir (`SB`) ou priorizar (`AH`); mudança de fronteiras | Agente + arquiteto | Arquiteto; revisor independente em `P2`/`P3` | `G1`, `G2` |
| T04 | [Registro de riscos](T04-registro-riscos.md) | `R-` | Riscos iniciais; cada achado, tratamento e revisão | Agente propõe; dono do risco | Dono do sistema; aceite pela autoridade da tabela | `G1`, `G5`, `G7` |
| T05 | [Relatório de auditoria](T05-relatorio-auditoria.md) | `F-` | Entrega de avaliação (`AH`); pré-release | Agente (Testing & Verification) | Dono/liderança de segurança | `G5`, `G7` |
| T06 | [Plano de remediação](T06-plano-remediacao.md) | REM- (local) | Após avaliação, antes de mudança relevante | Agente | Responsável técnico (P3: + segurança e mudanças) | `AH` fase de plano; antes de `ACT-4+` |
| T07 | [Aprovação de mudança](T07-aprovacao-mudanca.md) | `CHG-` | Toda mudança em produção (`ACT-6`) | Agente prepara; implementador | Pessoa autorizada (≠ implementador em `P2`/`P3`) | `G6` |
| T08 | [Plano de rollback](T08-plano-rollback.md) | `RB-` | Com cada T07; ensaio em HML | Implementador + agente | Responsável técnico | `G6` (`G5` ensaio) |
| T09 | [Plano de testes](T09-plano-testes.md) | `TP-` | Pré-release, reteste, `ACT-5` | Agente (Testing & Verification) | Responsável técnico (P3: + segurança) | `G5` |
| T10 | [Registro de exceções](T10-registro-excecoes.md) | `EXC-` | Requisito obrigatório ou prazo não cumprido | Agente redige; solicitante | Autoridade da tabela de risco (nunca o agente) | `G5`, `G6`, `G7` |
| T11 | [Relatório de evidências](T11-relatorio-evidencias.md) | `EV-` | Cada decisão de gate; reteste | Agente (Testing & Verification) | Revisor independente (P2/P3) | `G5`, todos |
| T12 | [Autorização e regras de engajamento](T12-autorizacao-regras-engajamento.md) | `AUT-` | Antes de `ACT-3` (e `ACT-2` formal em P3) | Agente prepara; autorizador e executor | Autorizador com autoridade sobre o ativo (P3: + segurança/jurídico) | `G0`, `G5`, `G7` |
| T13 | [Registro de incidente](T13-registro-incidente.md) | `INC-` | Suspeita ou ocorrência de incidente | Comandante do incidente | Comandante; encerramento pelo dono do sistema | `G7` / resposta a incidente |
| T14 | [Delegação e quadro de tarefas](T14-delegacao-quadro-tarefas.md) | `TASK-` | Orquestração multiagente | Agente principal | Orquestrador atribui; revisor aceita | Transversal; ver [AGENT_ORCHESTRATION.md](../AGENT_ORCHESTRATION.md) |

## Mínimos por nível de esforço

| Nível | Templates |
|---|---|
| Pontual | Conforme a classe de ação: T12 para `ACT-3` e para `ACT-2` em `P3`; T09 e *rollback* para `ACT-5`; T07/T08 para `ACT-6` |
| Projeto | T01, T02, T03, T04, T09, T11; em `AH`, também T05 e T06 |
| Programa | Todos os aplicáveis, mais T14 |

Fonte: [triagem-perfis.md, seção 6](../core/triagem-perfis.md#6-nível-de-esforço-e-artefatos-mínimos).

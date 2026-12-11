# T08 — Plano de Rollback

| Campo | Valor |
|---|---|
| ID | T08 |
| Versão | 1.0.0-rc.1 |
| Finalidade | Definir gatilhos, decisor, passos, dados, verificação e comunicação para reverter uma mudança |
| Quando usar | Com todo [T07](T07-aprovacao-mudanca.md) (`ACT-6`) e `ACT-5` quando aplicável; gates `G6` (e `G5` em ensaio) |
| Quem preenche | Implementador com o agente |
| Quem aprova | Responsável técnico; o aprovador do T07 confere |
| Relacionados | [autorizacao-mudancas.md](../core/autorizacao-mudancas.md#7-fluxo-de-mudança-desenvolvimento-homologação-produção), [gates.md](../core/gates.md#10-g6--deploy-e-mudança-em-produção), [T06](T06-plano-remediacao.md), [M15](../modules/M15-backup-continuidade-resiliencia.md) |

## Instruções de preenchimento

1. Gatilhos devem ser objetivos e mensuráveis (limiar, duração), não "se parecer ruim".
2. Defina quem decide o rollback e quem o executa, com suplente.
3. Diga se a recuperação de dados é por restauração ou por correção adiante, e o que se perde em cada caso.
4. Ensaie em HML quando viável; registre `EV-`. Sem ensaio, `NOT_TESTED` e justificativa.
5. Marque o que não é reversível (ver exemplos no T07) e proponha alternativa.
6. Sem segredos; referencie cofres e IDs de backup, não valores.

## 1. Identificação

| Campo | Valor |
|---|---|
| ID | RB-<NNN> |
| Mudança | <CHG-NNN> |
| Ativos | <A-NNN> |

## 2. Gatilhos e decisão

| Gatilho (métrica, limiar, duração) | Fonte de medição | Ação |
|---|---|---|
| <ex.: 5xx > 2% por 5 min> | <painel> | <rollback total/parcial> |

| Campo | Valor |
|---|---|
| Decisor / suplente | <papel> / <papel> |
| Executor | <papel> |
| Tempo estimado de rollback | <minutos> |

## 3. Passos

| # | Passo | Responsável | Verificação do passo |
|---|---|---|---|
| 1 | <...> | <...> | <...> |

## 4. Dados e backups

| Item | Registro |
|---|---|
| Estratégia (restaurar / corrigir adiante) | <...> |
| Backups a usar (ID, data, local, verificado?) | <...> |
| Perda de dados possível (janela) | <...> |
| Notas de irreversibilidade | <o que não volta; alternativa> |

## 5. Verificação, comunicação e ensaio

| Item | Registro |
|---|---|
| Verificação pós-rollback | <funcional + segurança> |
| Comunicação (quem, canal) | <...> |
| Ensaio | <data, ambiente, resultado, EV-NNN / NOT_TESTED: motivo> |

## Exemplo mínimo preenchido

| Campo | Valor |
|---|---|
| RB-001 / CHG-001 | Reverter para a imagem anterior de `api.example.com` |
| Gatilho | 5xx > 2% por 5 min, ou acesso entre tenants confirmado |
| Decisor / executor | Líder técnico (suplente: SRE) / engenheiro de plantão |
| Tempo | 15 min |
| Dados | Sem migração de esquema; correção adiante não necessária |
| Verificação | Smoke test e checagem de autorização com conta de teste |
| Ensaio | HML, 2026-12-14, PASS (EV-006, E3) |

## Erros comuns

- Gatilhos subjetivos ou sem dono da decisão.
- Backup citado sem verificação de restauração.
- Ignorar migrações de esquema ou dados que impedem voltar atrás.
- Rollback nunca ensaiado e sem justificativa.
- Não comunicar partes afetadas após o rollback.

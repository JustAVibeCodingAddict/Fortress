# Quadro de tarefas e dependências da construção

Estados: `TODO`, `IN_PROGRESS`, `IN_REVIEW`, `DONE`, `BLOCKED`. Executor, modelo e histórico de interrupções de cada tarefa: [REGISTRO_DELEGACAO.md](REGISTRO_DELEGACAO.md).

## Fases e dependências

| Fase | Tarefas | Depende de | Estado |
|---|---|---|---|
| F0 — Inspeção da especificação e plano | TASK-000 (principal) | — | DONE |
| F1 — Contrato, validador e briefing | TASK-000 | F0 | DONE |
| F2 — Núcleo (`core/`, `SKILL.md`, orquestração, checklists de processo) | TASK-000 | F1 | DONE |
| F3 — Pesquisa e registro de referências | TASK-021 | F1 | DONE |
| F4 — Templates | TASK-022 | F2 (core de evidências, autorização, risco, gates, triagem) | DONE |
| F5 — Módulos M01–M20 | TASK-001 a TASK-020 | F1, F3 (vinculação de referências) | DONE |
| F6 — Integração: vinculação ao registro, divergências de versão, matrizes geradas | TASK-000 | F3, F5 | DONE |
| F7 — Exemplos e cobertura de ameaças | TASK-023 a TASK-026 | F5, F6 (IDs reais na rastreabilidade) | DONE |
| F8 — Revisão defensiva independente | TASK-027 a TASK-029 | F2, F4, F5 | DONE |
| F9 — Correção dos achados | TASK-000 (núcleo) e TASK-031 a TASK-040 (módulos) | F8 | DONE |
| F10 — Revisão de documentação e consistência | TASK-030 | F7, F9 | DONE |
| F11 — Validação final, relatório de qualidade, ZIP e publicação no repositório | TASK-000 | F10 | DONE |
| F12 — Reteste independente das correções e piloto em projeto real | — | F11 | TODO (pendência para 1.0.0) |

## Dependências críticas observadas

- O registro de referências (F3) atrasou em relação aos primeiros módulos; os módulos concluídos antes dele foram vinculados ao registro na integração (F6) por script, com revisão manual dos casos sem correspondência.
- Exemplos (F7) dependem dos IDs reais de requisito; foram lançados só após a geração da matriz de rastreabilidade.
- Um artefato tem um único escritor ativo por vez; revisores escrevem apenas seus próprios arquivos de achados.
